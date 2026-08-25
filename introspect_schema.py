#!/usr/bin/env python3
"""Introspect a PostgreSQL database and emit a schema reference (Markdown + JSON).

Connection parameters come from CLI args (with defaults for this project). The
password is read from the PGPASSWORD environment variable, or an interactive
getpass prompt if that is unset, so it never has to be passed on the command
line. Two artifacts are produced:

  <prefix>.md    human-readable reference spec
  <prefix>.json  machine-readable model other projects can consume

Run:  python introspect_schema.py            (uses project defaults)
      python introspect_schema.py --help      (all options)
"""
from __future__ import annotations

import argparse
import datetime as dt
import decimal
import json
import os
import re
import sys
import uuid
from getpass import getpass

import psycopg
from psycopg import sql
from psycopg.rows import dict_row

KIND_LABEL = {
    "r": "table",
    "p": "partitioned table",
    "v": "view",
    "m": "materialized view",
    "f": "foreign table",
}
KIND_BUCKET = {
    "r": "tables",
    "p": "tables",
    "v": "views",
    "m": "materialized_views",
    "f": "foreign_tables",
}


def log(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


# --------------------------------------------------------------------------- #
# Serialization / formatting helpers
# --------------------------------------------------------------------------- #
def json_default(o):
    if isinstance(o, (dt.datetime, dt.date, dt.time)):
        return o.isoformat()
    if isinstance(o, dt.timedelta):
        return str(o)
    if isinstance(o, decimal.Decimal):
        return str(o)
    if isinstance(o, uuid.UUID):
        return str(o)
    if isinstance(o, (bytes, bytearray, memoryview)):
        return f"<bytes len={len(bytes(o))}>"
    if isinstance(o, (set, frozenset)):
        return list(o)
    return str(o)


def md_cell(v, maxlen: int = 80) -> str:
    if v is None:
        return "NULL"
    if isinstance(v, (dict, list)):
        s = json.dumps(v, default=json_default, ensure_ascii=False)
    elif isinstance(v, (bytes, bytearray, memoryview)):
        s = f"<bytes len={len(bytes(v))}>"
    else:
        s = str(v)
    s = s.replace("|", "\\|").replace("\r", " ").replace("\n", " ")
    if len(s) > maxlen:
        s = s[: maxlen - 3] + "..."
    return s


def human_size(n) -> str:
    if not n:
        return "-"
    size = float(n)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024:
            return f"{size:.0f} {unit}" if unit == "B" else f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} PB"


def anchor(text: str) -> str:
    a = re.sub(r"[^\w\- ]", "", text.lower())
    return a.replace(" ", "-")


# --------------------------------------------------------------------------- #
# Catalog queries
# --------------------------------------------------------------------------- #
def get_schemas(conn, requested):
    if requested and requested != ["all"]:
        return requested
    rows = conn.execute(
        """
        SELECT nspname
        FROM pg_namespace
        WHERE nspname <> 'information_schema'
          AND left(nspname, 3) <> 'pg_'
        ORDER BY nspname
        """
    ).fetchall()
    return [r["nspname"] for r in rows]


def get_extensions(conn):
    return conn.execute(
        "SELECT extname AS name, extversion AS version FROM pg_extension ORDER BY 1"
    ).fetchall()


def get_enums(conn, schemas):
    return conn.execute(
        """
        SELECT n.nspname AS schema, t.typname AS name,
               array_agg(e.enumlabel ORDER BY e.enumsortorder) AS labels
        FROM pg_type t
        JOIN pg_enum e ON e.enumtypid = t.oid
        JOIN pg_namespace n ON n.oid = t.typnamespace
        WHERE n.nspname = ANY(%s)
        GROUP BY n.nspname, t.typname
        ORDER BY 1, 2
        """,
        (schemas,),
    ).fetchall()


def get_sequences(conn, schemas):
    try:
        return conn.execute(
            """
            SELECT schemaname AS schema, sequencename AS name,
                   data_type::text AS data_type, start_value, min_value,
                   max_value, increment_by
            FROM pg_sequences
            WHERE schemaname = ANY(%s)
            ORDER BY 1, 2
            """,
            (schemas,),
        ).fetchall()
    except Exception as e:  # pragma: no cover - older servers
        log(f"  (sequences unavailable: {e})")
        return []


def get_functions(conn, schemas):
    try:
        return conn.execute(
            """
            SELECT n.nspname AS schema, p.proname AS name,
                   pg_get_function_arguments(p.oid) AS args,
                   pg_get_function_result(p.oid) AS returns,
                   CASE p.prokind WHEN 'f' THEN 'function' WHEN 'p' THEN 'procedure'
                        WHEN 'a' THEN 'aggregate' WHEN 'w' THEN 'window' END AS kind,
                   l.lanname AS language
            FROM pg_proc p
            JOIN pg_namespace n ON n.oid = p.pronamespace
            JOIN pg_language l ON l.oid = p.prolang
            WHERE n.nspname = ANY(%s)
            ORDER BY 1, 2
            """,
            (schemas,),
        ).fetchall()
    except Exception as e:  # pragma: no cover - older servers
        log(f"  (functions unavailable: {e})")
        return []


def get_relations(conn, schemas):
    return conn.execute(
        """
        SELECT c.oid, n.nspname AS schema, c.relname AS name, c.relkind,
               obj_description(c.oid) AS comment,
               pg_total_relation_size(c.oid) AS size_bytes,
               c.reltuples::bigint AS est_rows,
               CASE WHEN c.relkind = 'p' THEN pg_get_partkeydef(c.oid) END AS partition_key
        FROM pg_class c
        JOIN pg_namespace n ON n.oid = c.relnamespace
        WHERE c.relkind IN ('r', 'p', 'v', 'm', 'f')
          AND NOT c.relispartition
          AND n.nspname = ANY(%s)
        ORDER BY n.nspname,
                 CASE c.relkind WHEN 'r' THEN 1 WHEN 'p' THEN 1 WHEN 'f' THEN 2
                                WHEN 'v' THEN 3 WHEN 'm' THEN 4 ELSE 5 END,
                 c.relname
        """,
        (schemas,),
    ).fetchall()


def get_columns(conn, oid):
    return conn.execute(
        """
        SELECT a.attnum AS ordinal, a.attname AS name,
               pg_catalog.format_type(a.atttypid, a.atttypmod) AS data_type,
               a.attnotnull AS not_null,
               pg_get_expr(ad.adbin, ad.adrelid) AS default_expr,
               a.attidentity AS identity,
               a.attgenerated AS generated,
               col_description(a.attrelid, a.attnum) AS comment
        FROM pg_attribute a
        LEFT JOIN pg_attrdef ad ON ad.adrelid = a.attrelid AND ad.adnum = a.attnum
        WHERE a.attrelid = %s AND a.attnum > 0 AND NOT a.attisdropped
        ORDER BY a.attnum
        """,
        (oid,),
    ).fetchall()


def get_constraints(conn, oid):
    return conn.execute(
        """
        SELECT c.conname AS name, c.contype AS contype,
               pg_get_constraintdef(c.oid) AS definition,
               (SELECT array_agg(a.attname ORDER BY k.ord)
                  FROM unnest(c.conkey) WITH ORDINALITY AS k(attnum, ord)
                  JOIN pg_attribute a ON a.attrelid = c.conrelid AND a.attnum = k.attnum
               ) AS columns,
               CASE WHEN c.contype = 'f' THEN c.confrelid::regclass::text END AS ref_table,
               CASE WHEN c.contype = 'f' THEN (
                  SELECT array_agg(a.attname ORDER BY k.ord)
                    FROM unnest(c.confkey) WITH ORDINALITY AS k(attnum, ord)
                    JOIN pg_attribute a ON a.attrelid = c.confrelid AND a.attnum = k.attnum
               ) END AS ref_columns,
               CASE c.confupdtype WHEN 'a' THEN 'NO ACTION' WHEN 'r' THEN 'RESTRICT'
                    WHEN 'c' THEN 'CASCADE' WHEN 'n' THEN 'SET NULL'
                    WHEN 'd' THEN 'SET DEFAULT' END AS on_update,
               CASE c.confdeltype WHEN 'a' THEN 'NO ACTION' WHEN 'r' THEN 'RESTRICT'
                    WHEN 'c' THEN 'CASCADE' WHEN 'n' THEN 'SET NULL'
                    WHEN 'd' THEN 'SET DEFAULT' END AS on_delete
        FROM pg_constraint c
        WHERE c.conrelid = %s
        ORDER BY c.contype, c.conname
        """,
        (oid,),
    ).fetchall()


def get_indexes(conn, oid):
    return conn.execute(
        """
        SELECT i.relname AS name,
               pg_get_indexdef(ix.indexrelid) AS definition,
               ix.indisunique AS is_unique,
               ix.indisprimary AS is_primary
        FROM pg_index ix
        JOIN pg_class i ON i.oid = ix.indexrelid
        WHERE ix.indrelid = %s
        ORDER BY ix.indisprimary DESC, i.relname
        """,
        (oid,),
    ).fetchall()


def get_viewdef(conn, oid):
    try:
        return conn.execute(
            "SELECT pg_get_viewdef(%s, true) AS d", (oid,)
        ).fetchone()["d"]
    except Exception:
        return None


def get_exact_count(conn, schema, name):
    q = sql.SQL("SELECT count(*) AS n FROM {}.{}").format(
        sql.Identifier(schema), sql.Identifier(name)
    )
    try:
        return conn.execute(q).fetchone()["n"]
    except Exception as e:
        log(f"  (count skipped for {schema}.{name}: {str(e).splitlines()[0]})")
        return None


def get_sample(conn, schema, name, n):
    q = sql.SQL("SELECT * FROM {}.{} LIMIT %s").format(
        sql.Identifier(schema), sql.Identifier(name)
    )
    try:
        cur = conn.execute(q, (n,))
        cols = [d.name for d in cur.description]
        rows = cur.fetchall()
        return cols, rows
    except Exception as e:
        log(f"  (sample skipped for {schema}.{name}: {str(e).splitlines()[0]})")
        return [], []


# --------------------------------------------------------------------------- #
# Model assembly
# --------------------------------------------------------------------------- #
def process_relation(conn, rel, sample_n, do_exact):
    oid, schema, name, kind = rel["oid"], rel["schema"], rel["name"], rel["relkind"]
    columns = [dict(c) for c in get_columns(conn, oid)]

    pk = None
    fks, uniques, checks, others = [], [], [], []
    for c in get_constraints(conn, oid):
        ct = c["contype"]
        if ct == "p":
            pk = list(c["columns"] or [])
        elif ct == "f":
            fks.append(
                {
                    "name": c["name"],
                    "columns": list(c["columns"] or []),
                    "ref_table": c["ref_table"],
                    "ref_columns": list(c["ref_columns"] or []),
                    "on_update": c["on_update"],
                    "on_delete": c["on_delete"],
                    "definition": c["definition"],
                }
            )
        elif ct == "u":
            uniques.append(
                {"name": c["name"], "columns": list(c["columns"] or []),
                 "definition": c["definition"]}
            )
        elif ct == "c":
            checks.append({"name": c["name"], "definition": c["definition"]})
        else:
            others.append(
                {"name": c["name"], "type": ct, "definition": c["definition"]}
            )

    pkset = set(pk or [])
    for c in columns:
        c["in_primary_key"] = c["name"] in pkset

    indexes = [
        {"name": i["name"], "definition": i["definition"],
         "is_unique": i["is_unique"], "is_primary": i["is_primary"]}
        for i in get_indexes(conn, oid)
    ]

    est = rel["est_rows"]
    if est is not None and est < 0:
        est = None
    exact = None
    if do_exact and kind in ("r", "p", "m"):
        exact = get_exact_count(conn, schema, name)

    view_def = get_viewdef(conn, oid) if kind in ("v", "m") else None

    scols, srows = [], []
    if sample_n > 0 and kind in ("r", "p", "v", "m", "f"):
        scols, srows = get_sample(conn, schema, name, sample_n)

    return {
        "name": name,
        "kind": KIND_LABEL.get(kind, kind),
        "relkind": kind,
        "comment": rel["comment"],
        "approx_rows": est,
        "exact_rows": exact,
        "size_bytes": rel["size_bytes"],
        "partition_key": rel["partition_key"],
        "columns": columns,
        "primary_key": pk,
        "foreign_keys": fks,
        "unique_constraints": uniques,
        "check_constraints": checks,
        "other_constraints": others,
        "indexes": indexes,
        "view_definition": view_def,
        "sample_columns": scols,
        "sample_rows": srows,
    }


def build_model(conn, schemas, sample_n, do_exact):
    model = {
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "server": {},
        "extensions": [],
        "schemas": {},
    }
    model["server"]["version"] = conn.execute("SELECT version() AS v").fetchone()["v"]
    model["extensions"] = [dict(e) for e in get_extensions(conn)]

    for s in schemas:
        model["schemas"][s] = {
            "enums": [], "sequences": [], "tables": [], "views": [],
            "materialized_views": [], "foreign_tables": [], "functions": [],
        }

    for e in get_enums(conn, schemas):
        model["schemas"][e["schema"]]["enums"].append(
            {"name": e["name"], "labels": list(e["labels"])}
        )
    for q in get_sequences(conn, schemas):
        model["schemas"][q["schema"]]["sequences"].append(
            {k: q[k] for k in ("name", "data_type", "start_value",
                               "min_value", "max_value", "increment_by")}
        )
    for fn in get_functions(conn, schemas):
        model["schemas"][fn["schema"]]["functions"].append(
            {k: fn[k] for k in ("name", "args", "returns", "kind", "language")}
        )

    rels = get_relations(conn, schemas)
    log(f"Processing {len(rels)} relation(s) ...")
    for rel in rels:
        t = process_relation(conn, rel, sample_n, do_exact)
        model["schemas"][rel["schema"]][KIND_BUCKET[rel["relkind"]]].append(t)
        log(f"  {rel['schema']}.{rel['name']} ({KIND_LABEL.get(rel['relkind'], '?')})")
    return model


# --------------------------------------------------------------------------- #
# Markdown rendering
# --------------------------------------------------------------------------- #
def render_relation(L, schema, t, sample_n):
    L.append(f"#### `{schema}.{t['name']}` — {t['kind']}")
    L.append("")
    if t.get("comment"):
        L.append(t["comment"])
        L.append("")

    props = []
    if t.get("approx_rows") is not None:
        props.append(("Approx. rows", f"{t['approx_rows']:,}"))
    if t.get("exact_rows") is not None:
        props.append(("Exact rows", f"{t['exact_rows']:,}"))
    if t.get("size_bytes"):
        props.append(("Total size", human_size(t["size_bytes"])))
    if t.get("partition_key"):
        props.append(("Partitioning", t["partition_key"]))
    if props:
        L.append("| Property | Value |")
        L.append("|---|---|")
        for k, v in props:
            L.append(f"| {k} | {v} |")
        L.append("")

    if t["columns"]:
        L.append("**Columns**")
        L.append("")
        L.append("| # | Column | Type | Nullable | Default | Notes | Description |")
        L.append("|--:|---|---|:--:|---|---|---|")
        for c in t["columns"]:
            nullable = "yes" if not c["not_null"] else "no"
            default = md_cell(c["default_expr"]) if c["default_expr"] is not None else ""
            notes = []
            if c.get("in_primary_key"):
                notes.append("PK")
            if c["identity"] == "a":
                notes.append("identity always")
            elif c["identity"] == "d":
                notes.append("identity by default")
            if c["generated"] == "s":
                notes.append("generated")
            desc = md_cell(c["comment"]) if c["comment"] else ""
            L.append(
                f"| {c['ordinal']} | `{c['name']}` | {c['data_type']} | {nullable} "
                f"| {default} | {', '.join(notes)} | {desc} |"
            )
        L.append("")

    if t.get("primary_key"):
        cols = ", ".join(f"`{x}`" for x in t["primary_key"])
        L.append(f"**Primary key:** ({cols})")
        L.append("")

    if t["foreign_keys"]:
        L.append("**Foreign keys**")
        L.append("")
        for fk in t["foreign_keys"]:
            cols = ", ".join(f"`{x}`" for x in (fk["columns"] or []))
            rcols = ", ".join(f"`{x}`" for x in (fk["ref_columns"] or []))
            extra = []
            if fk.get("on_delete") and fk["on_delete"] != "NO ACTION":
                extra.append(f"ON DELETE {fk['on_delete']}")
            if fk.get("on_update") and fk["on_update"] != "NO ACTION":
                extra.append(f"ON UPDATE {fk['on_update']}")
            tail = f" — {', '.join(extra)}" if extra else ""
            L.append(f"- `{fk['name']}`: ({cols}) → `{fk['ref_table']}` ({rcols}){tail}")
        L.append("")

    if t["unique_constraints"]:
        L.append("**Unique constraints**")
        L.append("")
        for u in t["unique_constraints"]:
            cols = ", ".join(f"`{x}`" for x in (u["columns"] or []))
            L.append(f"- `{u['name']}`: ({cols})")
        L.append("")

    if t["check_constraints"]:
        L.append("**Check constraints**")
        L.append("")
        for ck in t["check_constraints"]:
            L.append(f"- `{ck['name']}`: {md_cell(ck['definition'], 200)}")
        L.append("")

    if t["indexes"]:
        L.append("**Indexes**")
        L.append("")
        for ix in t["indexes"]:
            flags = []
            if ix["is_primary"]:
                flags.append("primary")
            elif ix["is_unique"]:
                flags.append("unique")
            fl = f" ({', '.join(flags)})" if flags else ""
            L.append(f"- `{ix['name']}`{fl}: `{md_cell(ix['definition'], 200)}`")
        L.append("")

    if t.get("view_definition"):
        L.append("**Definition**")
        L.append("")
        L.append("```sql")
        L.append(t["view_definition"].rstrip())
        L.append("```")
        L.append("")

    if sample_n > 0:
        L.append(f"**Sample rows (up to {sample_n})**")
        L.append("")
        scols = t.get("sample_columns") or []
        srows = t.get("sample_rows") or []
        if scols and srows:
            L.append("| " + " | ".join(f"`{c}`" for c in scols) + " |")
            L.append("|" + "|".join("---" for _ in scols) + "|")
            for r in srows:
                L.append("| " + " | ".join(md_cell(r.get(c)) for c in scols) + " |")
        else:
            L.append("_No rows or not selectable._")
        L.append("")


def render_markdown(model, args):
    L = []
    srv = model["server"]
    schemas = model["schemas"]

    L.append(f"# Schema Reference — `{args.dbname}`")
    L.append("")
    L.append(
        f"_Generated {model['generated_at']} from "
        f"`{args.host}:{args.port}/{args.dbname}`._"
    )
    L.append("")
    L.append(
        "> **Note:** This document may include up to "
        f"{args.sample_rows} sample row(s) per table/view, which can contain real "
        "or sensitive data. Review before sharing externally."
    )
    L.append("")

    n_tables = sum(len(s["tables"]) for s in schemas.values())
    n_views = sum(len(s["views"]) for s in schemas.values())
    n_mv = sum(len(s["materialized_views"]) for s in schemas.values())
    n_ft = sum(len(s["foreign_tables"]) for s in schemas.values())
    n_enums = sum(len(s["enums"]) for s in schemas.values())
    n_seq = sum(len(s["sequences"]) for s in schemas.values())
    n_fn = sum(len(s["functions"]) for s in schemas.values())

    L.append(f"- **Server:** {srv.get('version', '?')}")
    L.append(f"- **Schemas:** {', '.join(sorted(schemas))}")
    L.append(
        f"- **Objects:** {n_tables} tables, {n_views} views, {n_mv} materialized "
        f"views, {n_ft} foreign tables, {n_enums} enums, {n_seq} sequences, "
        f"{n_fn} functions"
    )
    if model["extensions"]:
        exts = ", ".join(f"{e['name']} {e['version']}" for e in model["extensions"])
        L.append(f"- **Extensions:** {exts}")
    L.append("")

    L.append("## Contents")
    L.append("")
    for s in sorted(schemas):
        L.append(f"- [Schema `{s}`](#schema-{anchor(s)})")
    L.append("")

    for s in sorted(schemas):
        sd = schemas[s]
        L.append(f"## Schema `{s}`")
        L.append("")

        if sd["enums"]:
            L.append("### Enum types")
            L.append("")
            for e in sd["enums"]:
                labels = ", ".join(f"`{x}`" for x in e["labels"])
                L.append(f"- `{s}.{e['name']}`: {labels}")
            L.append("")

        if sd["sequences"]:
            L.append("### Sequences")
            L.append("")
            L.append("| Name | Type | Start | Min | Max | Increment |")
            L.append("|---|---|--:|--:|--:|--:|")
            for q in sd["sequences"]:
                L.append(
                    f"| `{q['name']}` | {q['data_type']} | {q['start_value']} "
                    f"| {q['min_value']} | {q['max_value']} | {q['increment_by']} |"
                )
            L.append("")

        rel_lines = []
        for t in sd["tables"]:
            for fk in t["foreign_keys"]:
                cols = ", ".join(fk["columns"] or [])
                rcols = ", ".join(fk["ref_columns"] or [])
                rel_lines.append(
                    f"- `{s}.{t['name']}` (`{cols}`) → `{fk['ref_table']}` (`{rcols}`)"
                )
        if rel_lines:
            L.append("### Foreign key relationships")
            L.append("")
            L.extend(rel_lines)
            L.append("")

        for bucket, label in (
            ("tables", "Tables"),
            ("views", "Views"),
            ("materialized_views", "Materialized views"),
            ("foreign_tables", "Foreign tables"),
        ):
            if not sd[bucket]:
                continue
            L.append(f"### {label}")
            L.append("")
            for t in sd[bucket]:
                render_relation(L, s, t, args.sample_rows)

        if sd["functions"]:
            L.append("### Functions & procedures")
            L.append("")
            for fn in sd["functions"]:
                L.append(
                    f"- `{fn['name']}({fn['args']})` → {fn['returns']} "
                    f"_[{fn['kind']}, {fn['language']}]_"
                )
            L.append("")

    return "\n".join(L) + "\n"


# --------------------------------------------------------------------------- #
# Entry point
# --------------------------------------------------------------------------- #
def parse_args():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--host", default="postgres.quant.mayberry.farm")
    p.add_argument("--port", default=5432, type=int)
    p.add_argument("--dbname", default="quant")
    p.add_argument("--user", default="quant")
    p.add_argument(
        "--schemas",
        default="all",
        help="'all' for every non-system schema, or a comma-separated list.",
    )
    p.add_argument("--sample-rows", dest="sample_rows", default=5, type=int)
    p.add_argument("--exact-count", dest="exact_count", action="store_true", default=True)
    p.add_argument("--no-exact-count", dest="exact_count", action="store_false")
    p.add_argument(
        "--timeout",
        default=30.0,
        type=float,
        help="Per-statement timeout in seconds for counts/samples.",
    )
    p.add_argument("--sslmode", default=None)
    p.add_argument("--out-prefix", dest="out_prefix", default="schema_reference")
    return p.parse_args()


def main():
    args = parse_args()

    password = os.environ.get("PGPASSWORD")
    if not password:
        password = getpass(
            f"Password for {args.user}@{args.host}:{args.port}/{args.dbname}: "
        )

    connect_kwargs = dict(
        host=args.host,
        port=args.port,
        dbname=args.dbname,
        user=args.user,
        password=password,
        connect_timeout=10,
        autocommit=True,
        row_factory=dict_row,
    )
    if args.sslmode:
        connect_kwargs["sslmode"] = args.sslmode

    log(f"Connecting to {args.host}:{args.port}/{args.dbname} as {args.user} ...")
    with psycopg.connect(**connect_kwargs) as conn:
        conn.execute(
            "SELECT set_config('statement_timeout', %s, false)",
            (str(int(args.timeout * 1000)),),
        )
        requested = ["all"] if args.schemas == "all" else [
            x.strip() for x in args.schemas.split(",") if x.strip()
        ]
        schemas = get_schemas(conn, requested)
        if not schemas:
            log("No non-system schemas found; nothing to document.")
            return
        log(f"Schemas: {', '.join(schemas)}")
        model = build_model(conn, schemas, args.sample_rows, args.exact_count)

    model["server"]["host"] = args.host
    model["server"]["database"] = args.dbname

    md_path = args.out_prefix + ".md"
    json_path = args.out_prefix + ".json"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(render_markdown(model, args))
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(model, f, default=json_default, ensure_ascii=False, indent=2)

    log(f"Wrote {md_path} and {json_path}")


if __name__ == "__main__":
    main()
