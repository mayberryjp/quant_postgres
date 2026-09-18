# Schema Reference — `quant`

_Generated 2026-09-18T02:44:10.634057+00:00 from `postgres.quant.mayberry.farm:5432/quant`._

> **Note:** This document may include up to 5 sample row(s) per table/view, which can contain real or sensitive data. Review before sharing externally.

- **Server:** PostgreSQL 16.15 on x86_64-pc-linux-musl, compiled by gcc (Alpine 15.2.0) 15.2.0, 64-bit
- **Schemas:** cash, cnbc, daily_bars, distill, execution, finbert, indicators, momentum, monitoring, positions, public, reddit, sentiment, signals, stickynotes, streamingchart, symbols, youtube
- **Objects:** 76 tables, 0 views, 0 materialized views, 0 foreign tables, 0 enums, 48 sequences, 1 functions
- **Extensions:** plpgsql 1.0

## Contents

- [Schema `cash`](#schema-cash)
- [Schema `cnbc`](#schema-cnbc)
- [Schema `daily_bars`](#schema-daily_bars)
- [Schema `distill`](#schema-distill)
- [Schema `execution`](#schema-execution)
- [Schema `finbert`](#schema-finbert)
- [Schema `indicators`](#schema-indicators)
- [Schema `momentum`](#schema-momentum)
- [Schema `monitoring`](#schema-monitoring)
- [Schema `positions`](#schema-positions)
- [Schema `public`](#schema-public)
- [Schema `reddit`](#schema-reddit)
- [Schema `sentiment`](#schema-sentiment)
- [Schema `signals`](#schema-signals)
- [Schema `stickynotes`](#schema-stickynotes)
- [Schema `streamingchart`](#schema-streamingchart)
- [Schema `symbols`](#schema-symbols)
- [Schema `youtube`](#schema-youtube)

## Schema `cash`

### Foreign key relationships

- `cash.accounts` (`owner_id`) → `cash.account_owners` (`id`)
- `cash.balances` (`account_id`) → `cash.accounts` (`id`)
- `cash.holds` (`account_id`) → `cash.accounts` (`id`)
- `cash.transactions` (`account_id`) → `cash.accounts` (`id`)

### Tables

#### `cash.account_owners` — table

| Property | Value |
|---|---|
| Exact rows | 0 |
| Total size | 16.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | uuid | no |  | PK |  |
| 2 | `external_ref` | character varying(128) | no |  |  |  |
| 3 | `name` | character varying(256) | no |  |  |  |
| 4 | `owner_type` | character varying(32) | no |  |  |  |
| 5 | `status` | character varying(32) | no | 'ACTIVE'::character varying |  |  |
| 6 | `created_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Unique constraints**

- `account_owners_external_ref_key`: (`external_ref`)

**Indexes**

- `account_owners_pkey` (primary): `CREATE UNIQUE INDEX account_owners_pkey ON cash.account_owners USING btree (id)`
- `account_owners_external_ref_key` (unique): `CREATE UNIQUE INDEX account_owners_external_ref_key ON cash.account_owners USING btree (external_ref)`

**Sample rows (up to 5)**

_No rows or not selectable._

#### `cash.accounts` — table

| Property | Value |
|---|---|
| Exact rows | 0 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | uuid | no |  | PK |  |
| 2 | `owner_id` | uuid | no |  |  |  |
| 3 | `account_number` | character varying(32) | no |  |  |  |
| 4 | `currency` | character(3) | no |  |  |  |
| 5 | `account_type` | character varying(32) | no | 'CASH'::character varying |  |  |
| 6 | `status` | character varying(32) | no | 'ACTIVE'::character varying |  |  |
| 7 | `created_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `accounts_owner_id_fkey`: (`owner_id`) → `cash.account_owners` (`id`)

**Unique constraints**

- `accounts_account_number_key`: (`account_number`)

**Indexes**

- `accounts_pkey` (primary): `CREATE UNIQUE INDEX accounts_pkey ON cash.accounts USING btree (id)`
- `accounts_account_number_key` (unique): `CREATE UNIQUE INDEX accounts_account_number_key ON cash.accounts USING btree (account_number)`
- `ix_accounts_owner_id`: `CREATE INDEX ix_accounts_owner_id ON cash.accounts USING btree (owner_id)`

**Sample rows (up to 5)**

_No rows or not selectable._

#### `cash.alembic_version_cash` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `version_num` | character varying(32) | no |  | PK |  |

**Primary key:** (`version_num`)

**Indexes**

- `alembic_version_cash_pkc` (primary): `CREATE UNIQUE INDEX alembic_version_cash_pkc ON cash.alembic_version_cash USING btree (version_num)`

**Sample rows (up to 5)**

| `version_num` |
|---|
| 0002 |

#### `cash.balances` — table

| Property | Value |
|---|---|
| Exact rows | 0 |
| Total size | 8.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `account_id` | uuid | no |  | PK |  |
| 2 | `currency` | character(3) | no |  |  |  |
| 3 | `current_balance` | numeric(20,8) | no | '0'::numeric |  |  |
| 4 | `reserved_balance` | numeric(20,8) | no | '0'::numeric |  |  |
| 5 | `available_balance` | numeric(20,8) | no | '0'::numeric |  |  |
| 6 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`account_id`)

**Foreign keys**

- `balances_account_id_fkey`: (`account_id`) → `cash.accounts` (`id`)

**Indexes**

- `balances_pkey` (primary): `CREATE UNIQUE INDEX balances_pkey ON cash.balances USING btree (account_id)`

**Sample rows (up to 5)**

_No rows or not selectable._

#### `cash.holds` — table

| Property | Value |
|---|---|
| Exact rows | 0 |
| Total size | 16.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | uuid | no |  | PK |  |
| 2 | `account_id` | uuid | no |  |  |  |
| 3 | `amount` | numeric(20,8) | no |  |  |  |
| 4 | `currency` | character(3) | no |  |  |  |
| 5 | `reason` | character varying(256) | no |  |  |  |
| 6 | `status` | character varying(32) | no | 'ACTIVE'::character varying |  |  |
| 7 | `reference_id` | character varying(128) | yes |  |  |  |
| 8 | `created_at` | timestamp with time zone | no | now() |  |  |
| 9 | `released_at` | timestamp with time zone | yes |  |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `holds_account_id_fkey`: (`account_id`) → `cash.accounts` (`id`)

**Indexes**

- `holds_pkey` (primary): `CREATE UNIQUE INDEX holds_pkey ON cash.holds USING btree (id)`
- `ix_holds_account_id`: `CREATE INDEX ix_holds_account_id ON cash.holds USING btree (account_id)`

**Sample rows (up to 5)**

_No rows or not selectable._

#### `cash.transactions` — table

| Property | Value |
|---|---|
| Exact rows | 0 |
| Total size | 48.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | uuid | no |  | PK |  |
| 2 | `account_id` | uuid | no |  |  |  |
| 3 | `direction` | character varying(16) | no |  |  |  |
| 4 | `amount` | numeric(20,8) | no |  |  |  |
| 5 | `currency` | character(3) | no |  |  |  |
| 6 | `transaction_type` | character varying(32) | no |  |  |  |
| 7 | `status` | character varying(32) | no | 'POSTED'::character varying |  |  |
| 8 | `balance_after` | numeric(20,8) | no |  |  |  |
| 9 | `transfer_group_id` | uuid | yes |  |  |  |
| 10 | `related_transaction_id` | uuid | yes |  |  |  |
| 11 | `reference_id` | character varying(128) | yes |  |  |  |
| 12 | `description` | character varying(512) | yes |  |  |  |
| 13 | `idempotency_key` | character varying(128) | no |  |  |  |
| 14 | `created_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `transactions_account_id_fkey`: (`account_id`) → `cash.accounts` (`id`)

**Unique constraints**

- `transactions_idempotency_key_key`: (`idempotency_key`)

**Indexes**

- `transactions_pkey` (primary): `CREATE UNIQUE INDEX transactions_pkey ON cash.transactions USING btree (id)`
- `ix_transactions_account_id`: `CREATE INDEX ix_transactions_account_id ON cash.transactions USING btree (account_id)`
- `ix_transactions_created_at`: `CREATE INDEX ix_transactions_created_at ON cash.transactions USING btree (created_at)`
- `ix_transactions_transfer_group_id`: `CREATE INDEX ix_transactions_transfer_group_id ON cash.transactions USING btree (transfer_group_id)`
- `transactions_idempotency_key_key` (unique): `CREATE UNIQUE INDEX transactions_idempotency_key_key ON cash.transactions USING btree (idempotency_key)`

**Sample rows (up to 5)**

_No rows or not selectable._

## Schema `cnbc`

### Sequences

| Name | Type | Start | Min | Max | Increment |
|---|---|--:|--:|--:|--:|
| `ingest_cursor_id_seq` | integer | 1 | 1 | 2147483647 | 1 |
| `ingest_runs_id_seq` | integer | 1 | 1 | 2147483647 | 1 |
| `processing_results_id_seq` | integer | 1 | 1 | 2147483647 | 1 |
| `shows_id_seq` | integer | 1 | 1 | 2147483647 | 1 |
| `transcripts_id_seq` | integer | 1 | 1 | 2147483647 | 1 |

### Foreign key relationships

- `cnbc.processing_results` (`transcript_id`) → `cnbc.transcripts` (`id`)
- `cnbc.transcripts` (`show_id`) → `cnbc.shows` (`id`)

### Tables

#### `cnbc.alembic_version_cnbc` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `version_num` | character varying(32) | no |  | PK |  |

**Primary key:** (`version_num`)

**Indexes**

- `alembic_version_cnbc_pkc` (primary): `CREATE UNIQUE INDEX alembic_version_cnbc_pkc ON cnbc.alembic_version_cnbc USING btree (version_num)`

**Sample rows (up to 5)**

| `version_num` |
|---|
| 0005_relocate_to_cnbc_schema |

#### `cnbc.ingest_cursor` — table

| Property | Value |
|---|---|
| Approx. rows | 1 |
| Exact rows | 1 |
| Total size | 80.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | integer | no | nextval('cnbc.ingest_cursor_id_seq'::regclass) | PK |  |
| 2 | `collection` | text | no |  |  |  |
| 3 | `last_addeddate` | timestamp with time zone | yes |  |  |  |
| 4 | `last_identifier` | text | yes |  |  |  |
| 5 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Unique constraints**

- `ingest_cursor_collection_key`: (`collection`)

**Indexes**

- `ingest_cursor_pkey` (primary): `CREATE UNIQUE INDEX ingest_cursor_pkey ON cnbc.ingest_cursor USING btree (id)`
- `ingest_cursor_collection_key` (unique): `CREATE UNIQUE INDEX ingest_cursor_collection_key ON cnbc.ingest_cursor USING btree (collection)`

**Sample rows (up to 5)**

| `id` | `collection` | `last_addeddate` | `last_identifier` | `updated_at` |
|---|---|---|---|---|
| 1 | TV-CNBC | 2026-09-18 07:11:22+09:00 | CNBC_20260917_210000_Fast_Money | 2026-09-18 11:19:10.041447+09:00 |

#### `cnbc.ingest_runs` — table

| Property | Value |
|---|---|
| Approx. rows | 73 |
| Exact rows | 75 |
| Total size | 104.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | integer | no | nextval('cnbc.ingest_runs_id_seq'::regclass) | PK |  |
| 2 | `run_date` | date | no |  |  |  |
| 3 | `started_at` | timestamp with time zone | yes |  |  |  |
| 4 | `completed_at` | timestamp with time zone | yes |  |  |  |
| 5 | `status` | text | no | 'running'::text |  |  |
| 6 | `shows_processed` | integer | no | 0 |  |  |
| 7 | `transcripts_fetched` | integer | no | 0 |  |  |
| 8 | `processed` | integer | no | 0 |  |  |
| 9 | `reprocessed` | integer | no | 0 |  |  |
| 12 | `failures` | integer | no | 0 |  |  |
| 13 | `heartbeat_at` | timestamp with time zone | yes |  |  |  |

**Primary key:** (`id`)

**Unique constraints**

- `ingest_runs_run_date_key`: (`run_date`)

**Indexes**

- `ingest_runs_pkey` (primary): `CREATE UNIQUE INDEX ingest_runs_pkey ON cnbc.ingest_runs USING btree (id)`
- `ingest_runs_run_date_key` (unique): `CREATE UNIQUE INDEX ingest_runs_run_date_key ON cnbc.ingest_runs USING btree (run_date)`

**Sample rows (up to 5)**

| `id` | `run_date` | `started_at` | `completed_at` | `status` | `shows_processed` | `transcripts_fetched` | `processed` | `reprocessed` | `failures` | `heartbeat_at` |
|---|---|---|---|---|---|---|---|---|---|---|
| 219 | 2026-08-12 | 2026-08-12 10:42:32.133340+09:00 | 2026-08-13 07:57:01.874051+09:00 | partial | 0 | 5 | 4 | 0 | 5 | 2026-08-13 07:57:01.874051+09:00 |
| 23 | 2026-07-10 | 2026-07-10 10:05:42.286966+09:00 | 2026-07-11 05:24:47.675550+09:00 | success | 0 | 5 | 6 | 0 | 3 | 2026-07-11 05:24:47.675550+09:00 |
| 1 | 2026-07-05 | 2026-07-05 13:09:20.064434+09:00 | 2026-07-06 03:00:05.405398+09:00 | success | 0 | 0 | 0 | 0 | 1 | 2026-07-06 03:00:05.405398+09:00 |
| 36 | 2026-07-12 | 2026-07-12 09:39:46.714464+09:00 | 2026-07-13 05:48:26.237577+09:00 | success | 0 | 0 | 0 | 0 | 1 | 2026-07-13 05:48:26.237577+09:00 |
| 4 | 2026-07-06 | 2026-07-07 03:00:00.000991+09:00 | 2026-07-07 03:00:01.678052+09:00 | partial | 0 | 0 | 0 | 0 | 1 | 2026-07-07 03:00:01.678052+09:00 |

#### `cnbc.processing_results` — table

| Property | Value |
|---|---|
| Approx. rows | 398 |
| Exact rows | 422 |
| Total size | 29.3 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | integer | no | nextval('cnbc.processing_results_id_seq'::regclass) | PK |  |
| 2 | `transcript_id` | integer | no |  |  |  |
| 3 | `request_id` | text | no |  |  |  |
| 4 | `service` | text | no |  |  |  |
| 5 | `request_payload` | jsonb | no |  |  |  |
| 6 | `response_payload` | jsonb | no |  |  |  |
| 7 | `summary` | text | no |  |  |  |
| 8 | `key_topics` | jsonb | no | '[]'::jsonb |  |  |
| 9 | `segments` | jsonb | no | '[]'::jsonb |  |  |
| 10 | `processing` | jsonb | no | '{}'::jsonb |  |  |
| 11 | `is_current` | boolean | no | true |  |  |
| 12 | `created_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `processing_results_transcript_id_fkey`: (`transcript_id`) → `cnbc.transcripts` (`id`) — ON DELETE CASCADE

**Unique constraints**

- `processing_results_request_id_key`: (`request_id`)

**Indexes**

- `processing_results_pkey` (primary): `CREATE UNIQUE INDEX processing_results_pkey ON cnbc.processing_results USING btree (id)`
- `ix_processing_results_transcript`: `CREATE INDEX ix_processing_results_transcript ON cnbc.processing_results USING btree (transcript_id)`
- `processing_results_request_id_key` (unique): `CREATE UNIQUE INDEX processing_results_request_id_key ON cnbc.processing_results USING btree (request_id)`
- `ux_processing_results_transcript` (unique): `CREATE UNIQUE INDEX ux_processing_results_transcript ON cnbc.processing_results USING btree (transcript_id)`

**Sample rows (up to 5)**

| `id` | `transcript_id` | `request_id` | `service` | `request_payload` | `response_payload` | `summary` | `key_topics` | `segments` | `processing` | `is_current` | `created_at` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 47 | 3108192a-a4aa-41ec-b966-fee0df6ba31f | quant-distill-api | {"text": "i think so. i think it finally hit him, and it hit me, like, this g... | {"source": {"source": "quant_cnbc", "observed_at": "2026-07-02T08:00:00Z", "s... | ### Chunk 1 **Transcript Summary** 1. **European Market Overview**:    - **Q2... | ["European Market Overview", "Chip Sector Specifics", "US Monetary Policy", "... | [{"role": null, "speaker": "Ritvik", "summary": ""}, {"role": null, "speaker"... | {"model": "phi4", "warnings": [], "chunk_count": 5, "token_usage": {"total_to... | True | 2026-08-16 14:54:28.320712+09:00 |
| 2 | 48 | a082e149-9828-4c4b-b5e1-fe843c36f12a | quant-distill-api | {"text": "giving the government a sizable stake in its business and the u.s. ... | {"source": {"source": "quant_cnbc", "observed_at": "2026-07-02T10:00:00Z", "s... | ### Chunk 1 **Transcript Summary (July 2, 2026)** 1. **Market Overview**:    ... | ["Market Overview", "U.S. World Cup Performance", "AI and Government Stake", ... | [{"role": "co-host", "speaker": "Becky Quick", "summary": "Provides an overvi... | {"model": "phi4", "warnings": [], "chunk_count": 12, "token_usage": {"total_t... | True | 2026-08-16 15:04:28.665062+09:00 |
| 3 | 51 | a80e861b-fa20-4401-b73d-74490831e1f4 | quant-distill-api | {"text": ">> welcome to power lunch. i'm kelly evans. brian sullivan will be ... | {"source": {"source": "quant_cnbc", "observed_at": "2026-07-02T18:00:00Z", "s... | ### Chunk 1 **Transcript Summary** 1. **Market Overview**:     - **Stock Mark... | ["Market Overview", "Panel Discussion with Financial Experts", "Sector Analys... | [{"role": "CIO Wealth and Investment Management at Wells Fargo", "speaker": "... | {"model": "phi4", "warnings": ["watchlist enrichment failed for 000660.KR (SO... | True | 2026-08-16 15:14:29.062865+09:00 |
| 4 | 52 | 603ffe55-0beb-4fc5-959e-3d40f69a3ad2 | quant-distill-api | {"text": "happening tonight on fast money. our own joe kernen sitting down ex... | {"source": {"source": "quant_cnbc", "observed_at": "2026-07-02T19:00:00Z", "s... | ### Chunk 1 **Transcript Summary** 1. **Market Overview**:     - **Fast Money... | ["Market Overview", "Guest Analysis on Markets (Jeremy Siegel)", "Technical I... | [{"role": "Narrator/Participants", "speaker": "Various", "summary": "An intro... | {"model": "phi4", "warnings": [], "chunk_count": 5, "token_usage": {"total_to... | True | 2026-08-16 15:18:29.196980+09:00 |
| 5 | 53 | 295d8bf7-a514-49e8-be57-40c2d4c4834c | quant-distill-api | {"text": ">> live from the nasdaq market site in the heart of new york city's... | {"source": {"source": "quant_cnbc", "observed_at": "2026-07-02T21:00:00Z", "s... | ### Chunk 1 **Fast Money Transcript Summary**  1. **Apple's Market Performanc... | ["Apple's Market Performance", "Broader Market Trends", "Guest Insights from ... | [{"role": "Anchor", "speaker": "Melissa Lee", "summary": "Kickstarts discussi... | {"model": "phi4", "warnings": [], "chunk_count": 6, "token_usage": {"total_to... | True | 2026-08-16 15:23:29.368691+09:00 |

#### `cnbc.shows` — table

| Property | Value |
|---|---|
| Exact rows | 0 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | integer | no | nextval('cnbc.shows_id_seq'::regclass) | PK |  |
| 2 | `slug` | text | no |  |  |  |
| 3 | `display_name` | text | no |  |  |  |
| 4 | `archive_query` | text | yes |  |  |  |
| 5 | `enabled` | boolean | no | true |  |  |
| 6 | `created_at` | timestamp with time zone | no | now() |  |  |
| 7 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Unique constraints**

- `shows_slug_key`: (`slug`)

**Indexes**

- `shows_pkey` (primary): `CREATE UNIQUE INDEX shows_pkey ON cnbc.shows USING btree (id)`
- `shows_slug_key` (unique): `CREATE UNIQUE INDEX shows_slug_key ON cnbc.shows USING btree (slug)`

**Sample rows (up to 5)**

_No rows or not selectable._

#### `cnbc.transcripts` — table

| Property | Value |
|---|---|
| Approx. rows | 422 |
| Exact rows | 422 |
| Total size | 17.9 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | integer | no | nextval('cnbc.transcripts_id_seq'::regclass) | PK |  |
| 2 | `archive_identifier` | text | no |  |  |  |
| 3 | `show_id` | integer | yes |  |  |  |
| 4 | `show_slug` | text | yes |  |  |  |
| 5 | `air_date` | date | no |  |  |  |
| 6 | `broadcast_start` | timestamp with time zone | yes |  |  |  |
| 7 | `title` | text | yes |  |  |  |
| 8 | `source_url` | text | no |  |  |  |
| 9 | `caption_file` | text | yes |  |  |  |
| 10 | `content_hash` | text | yes |  |  |  |
| 11 | `raw_text` | text | yes |  |  |  |
| 12 | `status` | text | no | 'discovered'::text |  |  |
| 13 | `attempts` | integer | no | 0 |  |  |
| 14 | `last_error` | text | yes |  |  |  |
| 15 | `archive_addeddate` | timestamp with time zone | yes |  |  |  |
| 16 | `discovered_at` | timestamp with time zone | no | now() |  |  |
| 17 | `fetched_at` | timestamp with time zone | yes |  |  |  |
| 18 | `processed_at` | timestamp with time zone | yes |  |  |  |
| 20 | `distill_job_id` | text | yes |  |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `transcripts_show_id_fkey`: (`show_id`) → `cnbc.shows` (`id`)

**Unique constraints**

- `transcripts_archive_identifier_key`: (`archive_identifier`)
- `transcripts_content_hash_key`: (`content_hash`)

**Indexes**

- `transcripts_pkey` (primary): `CREATE UNIQUE INDEX transcripts_pkey ON cnbc.transcripts USING btree (id)`
- `ix_transcripts_addeddate`: `CREATE INDEX ix_transcripts_addeddate ON cnbc.transcripts USING btree (archive_addeddate)`
- `ix_transcripts_air_date`: `CREATE INDEX ix_transcripts_air_date ON cnbc.transcripts USING btree (air_date)`
- `ix_transcripts_distill_job`: `CREATE INDEX ix_transcripts_distill_job ON cnbc.transcripts USING btree (distill_job_id) WHERE (distill_job_id IS NOT NULL)`
- `ix_transcripts_show`: `CREATE INDEX ix_transcripts_show ON cnbc.transcripts USING btree (show_id)`
- `ix_transcripts_status`: `CREATE INDEX ix_transcripts_status ON cnbc.transcripts USING btree (status)`
- `transcripts_archive_identifier_key` (unique): `CREATE UNIQUE INDEX transcripts_archive_identifier_key ON cnbc.transcripts USING btree (archive_identifier)`
- `transcripts_content_hash_key` (unique): `CREATE UNIQUE INDEX transcripts_content_hash_key ON cnbc.transcripts USING btree (content_hash)`

**Sample rows (up to 5)**

| `id` | `archive_identifier` | `show_id` | `show_slug` | `air_date` | `broadcast_start` | `title` | `source_url` | `caption_file` | `content_hash` | `raw_text` | `status` | `attempts` | `last_error` | `archive_addeddate` | `discovered_at` | `fetched_at` | `processed_at` | `distill_job_id` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1674 | CNBC_20260813_210000_Fast_Money | NULL | Fast_Money | 2026-08-13 | 2026-08-14 06:00:00+09:00 | Fast Money : CNBC : August 13, 2026 5:00pm-6:00pm EDT | https://archive.org/details/CNBC_20260813_210000_Fast_Money | item-page | 5dcd55004f098e25324de633ca523d2355ce50e12b3b15580b8df17763ab6043 | >> live from the nasdaq market site in the heart of new york city's times squ... | done | 2 | NULL | 2026-08-14 06:00:00+09:00 | 2026-08-14 09:08:59.852302+09:00 | 2026-08-15 16:56:20.716550+09:00 | 2026-08-17 18:04:22.997827+09:00 | NULL |
| 1849 | CNBC_20260817_100000_Squawk_Box | NULL | Squawk_Box | 2026-08-17 | 2026-08-17 19:00:00+09:00 | Squawk Box | https://archive.org/details/CNBC_20260817_100000_Squawk_Box | item-page | 746e20f6635d4c6c27d5aee842169577e28243821e7867aa8f7027fc3d6f1355 | read on the state of the consumer when walmart, target and other big names re... | done | 1 | NULL | 2026-08-18 11:36:03+09:00 | 2026-08-18 14:47:47.991800+09:00 | 2026-08-18 18:47:53.833382+09:00 | 2026-08-18 18:59:37.275244+09:00 | NULL |
| 1538 | CNBC_20260810_080000_Squawk_Box_Europe | NULL | Squawk_Box_Europe | 2026-08-10 | 2026-08-10 17:00:00+09:00 | Squawk Box Europe | https://archive.org/details/CNBC_20260810_080000_Squawk_Box_Europe | item-page | 201cd93bb11ed880a035c19273af6eb7884be36d1b3b578fa784e07721f89c12 | these jobs all have to be pretty similar. ♪♪ -sign up and join the team at "c... | done | 3 | NULL | 2026-08-10 18:10:42+09:00 | 2026-08-10 21:07:29.410318+09:00 | 2026-08-15 16:55:48.085796+09:00 | 2026-08-17 14:05:45.534550+09:00 | NULL |
| 1598 | CNBC_20260811_220000_Mad_Money | NULL | Mad_Money | 2026-08-11 | 2026-08-12 07:00:00+09:00 | Mad Money : CNBC : August 11, 2026 6:00pm-7:00pm EDT | https://archive.org/details/CNBC_20260811_220000_Mad_Money | item-page | 32dc75c67508735c5de12b465ba5faf53f35fc5479fa4f80bfcd5e2bf4a8a431 | >> julie kick off final trades. julie carter. >> by bristol-myers squibb. >> ... | done | 2 | NULL | 2026-08-12 07:00:00+09:00 | 2026-08-12 10:42:32.708483+09:00 | 2026-08-15 16:56:03.578444+09:00 | 2026-08-17 15:29:08.741155+09:00 | NULL |
| 1704 | CNBC_20260814_100000_Squawk_Box | NULL | Squawk_Box | 2026-08-14 | 2026-08-14 19:00:00+09:00 | Squawk Box | https://archive.org/details/CNBC_20260814_100000_Squawk_Box | item-page | 06f62cb356f806e6ee2d82d41b41d03861a15261b8362bdf34fcc20e6a6c4f1b | workday shares seeing their best day in a decade on a record a private equity... | done | 3 | NULL | 2026-08-14 23:04:38+09:00 | 2026-08-15 01:52:46.414412+09:00 | 2026-08-15 16:56:24.853165+09:00 | 2026-08-17 18:20:23.720472+09:00 | NULL |

## Schema `daily_bars`

### Sequences

| Name | Type | Start | Min | Max | Increment |
|---|---|--:|--:|--:|--:|
| `corporate_actions_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `daily_bars_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `missing_bars_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `symbol_backfill_status_symbol_id_seq` | integer | 1 | 1 | 2147483647 | 1 |
| `vendor_bar_runs_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `vendor_bar_sources_id_seq` | integer | 1 | 1 | 2147483647 | 1 |

### Foreign key relationships

- `daily_bars.corporate_actions` (`vendor_source_id`) → `daily_bars.vendor_bar_sources` (`id`)
- `daily_bars.daily_bars` (`vendor_bar_run_id`) → `daily_bars.vendor_bar_runs` (`id`)
- `daily_bars.daily_bars` (`vendor_source_id`) → `daily_bars.vendor_bar_sources` (`id`)
- `daily_bars.missing_bars` (`vendor_bar_run_id`) → `daily_bars.vendor_bar_runs` (`id`)
- `daily_bars.missing_bars` (`vendor_source_id`) → `daily_bars.vendor_bar_sources` (`id`)
- `daily_bars.vendor_bar_runs` (`vendor_source_id`) → `daily_bars.vendor_bar_sources` (`id`)

### Tables

#### `daily_bars.alembic_version_daily_bars` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `version_num` | character varying(32) | no |  | PK |  |

**Primary key:** (`version_num`)

**Indexes**

- `alembic_version_daily_bars_pkc` (primary): `CREATE UNIQUE INDEX alembic_version_daily_bars_pkc ON daily_bars.alembic_version_daily_bars USING btree (version_num)`

**Sample rows (up to 5)**

| `version_num` |
|---|
| 0004_rename_schema_to_daily_bars |

#### `daily_bars.corporate_actions` — table

| Property | Value |
|---|---|
| Exact rows | 0 |
| Total size | 32.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('daily_bars.corporate_actions_id_seq'::regclass) | PK |  |
| 2 | `symbol_id` | integer | no |  |  |  |
| 3 | `ticker` | text | no |  |  |  |
| 4 | `action_type` | text | no |  |  |  |
| 5 | `ex_date` | date | no |  |  |  |
| 6 | `record_date` | date | yes |  |  |  |
| 7 | `payment_date` | date | yes |  |  |  |
| 8 | `split_from` | numeric(18,6) | yes |  |  |  |
| 9 | `split_to` | numeric(18,6) | yes |  |  |  |
| 10 | `cash_amount` | numeric(18,6) | yes |  |  |  |
| 11 | `currency` | text | yes |  |  |  |
| 12 | `old_ticker` | text | yes |  |  |  |
| 13 | `new_ticker` | text | yes |  |  |  |
| 14 | `vendor_source_id` | integer | yes |  |  |  |
| 15 | `raw_payload` | json | yes |  |  |  |
| 16 | `created_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `corporate_actions_vendor_source_id_fkey`: (`vendor_source_id`) → `daily_bars.vendor_bar_sources` (`id`)

**Indexes**

- `corporate_actions_pkey` (primary): `CREATE UNIQUE INDEX corporate_actions_pkey ON daily_bars.corporate_actions USING btree (id)`
- `ix_corporate_actions_symbol_date`: `CREATE INDEX ix_corporate_actions_symbol_date ON daily_bars.corporate_actions USING btree (symbol_id, ex_date)`
- `ix_corporate_actions_type`: `CREATE INDEX ix_corporate_actions_type ON daily_bars.corporate_actions USING btree (action_type)`

**Sample rows (up to 5)**

_No rows or not selectable._

#### `daily_bars.daily_bars` — table

| Property | Value |
|---|---|
| Approx. rows | 5,052,846 |
| Exact rows | 5,325,358 |
| Total size | 1.7 GB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('daily_bars.daily_bars_id_seq'::regclass) | PK |  |
| 2 | `symbol_id` | integer | no |  |  |  |
| 3 | `ticker` | text | no |  |  |  |
| 4 | `bar_date` | date | no |  |  |  |
| 5 | `adjustment_type` | text | no | 'unadjusted'::text |  |  |
| 6 | `open` | numeric(18,6) | no |  |  |  |
| 7 | `high` | numeric(18,6) | no |  |  |  |
| 8 | `low` | numeric(18,6) | no |  |  |  |
| 9 | `close` | numeric(18,6) | no |  |  |  |
| 10 | `volume` | bigint | no |  |  |  |
| 11 | `vwap` | numeric(18,6) | yes |  |  |  |
| 12 | `transactions` | integer | yes |  |  |  |
| 13 | `vendor_source_id` | integer | no |  |  |  |
| 14 | `vendor_bar_run_id` | bigint | yes |  |  |  |
| 15 | `fetched_at` | timestamp with time zone | no |  |  |  |
| 16 | `created_at` | timestamp with time zone | no | now() |  |  |
| 17 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `daily_bars_vendor_bar_run_id_fkey`: (`vendor_bar_run_id`) → `daily_bars.vendor_bar_runs` (`id`)
- `daily_bars_vendor_source_id_fkey`: (`vendor_source_id`) → `daily_bars.vendor_bar_sources` (`id`)

**Unique constraints**

- `uq_daily_bars_symbol_date_adj`: (`symbol_id`, `bar_date`, `adjustment_type`)

**Indexes**

- `daily_bars_pkey` (primary): `CREATE UNIQUE INDEX daily_bars_pkey ON daily_bars.daily_bars USING btree (id)`
- `ix_daily_bars_bar_date`: `CREATE INDEX ix_daily_bars_bar_date ON daily_bars.daily_bars USING btree (bar_date)`
- `ix_daily_bars_run_id`: `CREATE INDEX ix_daily_bars_run_id ON daily_bars.daily_bars USING btree (vendor_bar_run_id)`
- `ix_daily_bars_ticker_date`: `CREATE INDEX ix_daily_bars_ticker_date ON daily_bars.daily_bars USING btree (ticker, bar_date)`
- `uq_daily_bars_symbol_date_adj` (unique): `CREATE UNIQUE INDEX uq_daily_bars_symbol_date_adj ON daily_bars.daily_bars USING btree (symbol_id, bar_date, adjustment_type)`

**Sample rows (up to 5)**

| `id` | `symbol_id` | `ticker` | `bar_date` | `adjustment_type` | `open` | `high` | `low` | `close` | `volume` | `vwap` | `transactions` | `vendor_source_id` | `vendor_bar_run_id` | `fetched_at` | `created_at` | `updated_at` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1047464 | 3627 | EPM | 2026-04-10 | unadjusted | 4.400000 | 4.450000 | 4.370000 | 4.440000 | 216618 | 4.412300 | 2195 | 1 | 2692 | 2026-08-19 20:52:33.775202+09:00 | 2026-06-10 15:26:11.371789+09:00 | 2026-08-19 20:52:33.777818+09:00 |
| 289476 | 760 | ARTC | 2026-06-09 | unadjusted | 9.925000 | 9.930000 | 9.920000 | 9.920000 | 11794 | 9.920400 | 47 | 1 | 2692 | 2026-08-19 20:50:51.055459+09:00 | 2026-06-10 11:19:45.047377+09:00 | 2026-08-19 20:50:51.057088+09:00 |
| 290962 | 774 | ARXS | 2026-06-09 | unadjusted | 40.590000 | 42.130000 | 39.420000 | 40.770000 | 780147 | 40.694400 | 11689 | 1 | 2692 | 2026-08-19 20:50:51.367933+09:00 | 2026-06-10 11:19:56.084078+09:00 | 2026-08-19 20:50:51.369156+09:00 |
| 290959 | 771 | ARWG | 2026-06-09 | unadjusted | 24.630000 | 24.874900 | 24.500000 | 24.874900 | 1092 | 24.706600 | 13 | 1 | 2692 | 2026-08-19 20:50:51.362378+09:00 | 2026-06-10 11:19:54.297936+09:00 | 2026-08-19 20:50:51.364049+09:00 |
| 293251 | 787 | ASD | 2026-06-09 | unadjusted | 25.034100 | 25.034100 | 25.034100 | 25.034100 | 70 | 25.005500 | 5 | 1 | 2692 | 2026-08-19 20:50:51.930281+09:00 | 2026-06-10 11:20:51.782528+09:00 | 2026-08-19 20:50:51.940300+09:00 |

#### `daily_bars.missing_bars` — table

| Property | Value |
|---|---|
| Approx. rows | 353,532 |
| Exact rows | 374,618 |
| Total size | 62.0 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('daily_bars.missing_bars_id_seq'::regclass) | PK |  |
| 2 | `symbol_id` | integer | no |  |  |  |
| 3 | `ticker` | text | no |  |  |  |
| 4 | `bar_date` | date | no |  |  |  |
| 5 | `vendor_source_id` | integer | no |  |  |  |
| 6 | `vendor_bar_run_id` | bigint | yes |  |  |  |
| 7 | `reason` | text | yes |  |  |  |
| 8 | `created_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `missing_bars_vendor_bar_run_id_fkey`: (`vendor_bar_run_id`) → `daily_bars.vendor_bar_runs` (`id`)
- `missing_bars_vendor_source_id_fkey`: (`vendor_source_id`) → `daily_bars.vendor_bar_sources` (`id`)

**Unique constraints**

- `uq_missing_bars_symbol_date_vendor`: (`symbol_id`, `bar_date`, `vendor_source_id`)

**Indexes**

- `missing_bars_pkey` (primary): `CREATE UNIQUE INDEX missing_bars_pkey ON daily_bars.missing_bars USING btree (id)`
- `uq_missing_bars_symbol_date_vendor` (unique): `CREATE UNIQUE INDEX uq_missing_bars_symbol_date_vendor ON daily_bars.missing_bars USING btree (symbol_id, bar_date, vendor_source_id)`

**Sample rows (up to 5)**

| `id` | `symbol_id` | `ticker` | `bar_date` | `vendor_source_id` | `vendor_bar_run_id` | `reason` | `created_at` |
|---|---|---|---|---|---|---|---|
| 1 | 80 | ABRPD | 2025-06-09 | 1 | 2 | no bars returned by vendor | 2026-06-09 13:07:26.736111+09:00 |
| 2 | 81 | ABRPE | 2025-06-09 | 1 | 2 | no bars returned by vendor | 2026-06-09 13:07:27.468334+09:00 |
| 3 | 82 | ABRPF | 2025-06-09 | 1 | 2 | no bars returned by vendor | 2026-06-09 13:07:28.219822+09:00 |
| 4 | 142 | ACPPA | 2025-06-09 | 1 | 2 | no bars returned by vendor | 2026-06-09 13:19:29.462874+09:00 |
| 5 | 147 | ACRPC | 2025-06-09 | 1 | 2 | no bars returned by vendor | 2026-06-09 13:20:28.021924+09:00 |

#### `daily_bars.symbol_backfill_status` — table

| Property | Value |
|---|---|
| Exact rows | 0 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `symbol_id` | integer | no | nextval('daily_bars.symbol_backfill_status_symbol_id_seq'::regclass) | PK |  |
| 2 | `ticker` | text | no |  |  |  |
| 3 | `query_start_date` | date | no |  |  |  |
| 4 | `query_end_date` | date | no |  |  |  |
| 5 | `bars_returned` | integer | no | 0 |  |  |
| 6 | `last_queried_at` | timestamp with time zone | no | now() |  |  |
| 7 | `created_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`symbol_id`)

**Indexes**

- `symbol_backfill_status_pkey` (primary): `CREATE UNIQUE INDEX symbol_backfill_status_pkey ON daily_bars.symbol_backfill_status USING btree (symbol_id)`
- `ix_symbol_backfill_status_ticker`: `CREATE INDEX ix_symbol_backfill_status_ticker ON daily_bars.symbol_backfill_status USING btree (ticker)`

**Sample rows (up to 5)**

_No rows or not selectable._

#### `daily_bars.vendor_bar_runs` — table

| Property | Value |
|---|---|
| Approx. rows | 2,716 |
| Exact rows | 2,716 |
| Total size | 568.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('daily_bars.vendor_bar_runs_id_seq'::regclass) | PK |  |
| 2 | `vendor_source_id` | integer | no |  |  |  |
| 3 | `status` | text | no | 'running'::text |  |  |
| 4 | `mode` | text | no |  |  |  |
| 5 | `requested_start_date` | date | no |  |  |  |
| 6 | `requested_end_date` | date | no |  |  |  |
| 7 | `symbols_requested` | integer | yes | 0 |  |  |
| 8 | `symbols_succeeded` | integer | yes | 0 |  |  |
| 9 | `symbols_failed` | integer | yes | 0 |  |  |
| 10 | `bars_upserted` | integer | yes | 0 |  |  |
| 11 | `errors` | integer | yes | 0 |  |  |
| 12 | `error_message` | text | yes |  |  |  |
| 13 | `duration_seconds` | double precision | yes |  |  |  |
| 14 | `started_at` | timestamp with time zone | no | now() |  |  |
| 15 | `finished_at` | timestamp with time zone | yes |  |  |  |
| 16 | `heartbeat_at` | timestamp with time zone | yes |  |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `vendor_bar_runs_vendor_source_id_fkey`: (`vendor_source_id`) → `daily_bars.vendor_bar_sources` (`id`)

**Indexes**

- `vendor_bar_runs_pkey` (primary): `CREATE UNIQUE INDEX vendor_bar_runs_pkey ON daily_bars.vendor_bar_runs USING btree (id)`

**Sample rows (up to 5)**

| `id` | `vendor_source_id` | `status` | `mode` | `requested_start_date` | `requested_end_date` | `symbols_requested` | `symbols_succeeded` | `symbols_failed` | `bars_upserted` | `errors` | `error_message` | `duration_seconds` | `started_at` | `finished_at` | `heartbeat_at` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 1 | completed | backfill | 2025-06-02 | 2025-06-06 | 1 | 1 | 0 | 5 | 0 | NULL | NULL | 2026-06-09 16:53:11.797543+09:00 | 2026-06-09 16:53:12.375424+09:00 | NULL |
| 5 | 1 | completed | backfill | 2025-06-19 | 2025-06-19 | 1 | 1 | 0 | 0 | 0 | NULL | NULL | 2026-06-09 16:53:12.378036+09:00 | 2026-06-09 16:53:12.915751+09:00 | NULL |
| 6 | 1 | completed | backfill | 2025-07-04 | 2025-07-04 | 1 | 1 | 0 | 0 | 0 | NULL | NULL | 2026-06-09 16:53:12.918064+09:00 | 2026-06-09 16:54:12.589390+09:00 | NULL |
| 7 | 1 | completed | backfill | 2025-09-01 | 2025-09-01 | 1 | 1 | 0 | 0 | 0 | NULL | NULL | 2026-06-09 16:54:12.591672+09:00 | 2026-06-09 16:54:13.136191+09:00 | NULL |
| 8 | 1 | completed | backfill | 2025-11-27 | 2025-11-27 | 1 | 1 | 0 | 0 | 0 | NULL | NULL | 2026-06-09 16:54:13.138551+09:00 | 2026-06-09 16:55:12.557956+09:00 | NULL |

#### `daily_bars.vendor_bar_sources` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 48.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | integer | no | nextval('daily_bars.vendor_bar_sources_id_seq'::regclass) | PK |  |
| 2 | `vendor_name` | text | no |  |  |  |
| 3 | `description` | text | yes |  |  |  |
| 4 | `created_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Unique constraints**

- `vendor_bar_sources_vendor_name_key`: (`vendor_name`)

**Indexes**

- `vendor_bar_sources_pkey` (primary): `CREATE UNIQUE INDEX vendor_bar_sources_pkey ON daily_bars.vendor_bar_sources USING btree (id)`
- `vendor_bar_sources_vendor_name_key` (unique): `CREATE UNIQUE INDEX vendor_bar_sources_vendor_name_key ON daily_bars.vendor_bar_sources USING btree (vendor_name)`

**Sample rows (up to 5)**

| `id` | `vendor_name` | `description` | `created_at` |
|---|---|---|---|
| 1 | polygon | Polygon.io aggregates/bars API | 2026-06-09 12:37:32.492074+09:00 |

## Schema `distill`

### Sequences

| Name | Type | Start | Min | Max | Increment |
|---|---|--:|--:|--:|--:|
| `jobs_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `run_metrics_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |

### Tables

#### `distill.alembic_version_distill` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `version_num` | character varying(32) | no |  | PK |  |

**Primary key:** (`version_num`)

**Indexes**

- `alembic_version_distill_pkc` (primary): `CREATE UNIQUE INDEX alembic_version_distill_pkc ON distill.alembic_version_distill USING btree (version_num)`

**Sample rows (up to 5)**

| `version_num` |
|---|
| 0002_jobs |

#### `distill.jobs` — table

| Property | Value |
|---|---|
| Approx. rows | 3,223 |
| Exact rows | 3,130 |
| Total size | 67.0 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('distill.jobs_id_seq'::regclass) | PK |  |
| 2 | `job_id` | character varying(36) | no |  |  |  |
| 3 | `endpoint` | character varying(32) | no |  |  |  |
| 4 | `status` | character varying(16) | no |  |  |  |
| 5 | `source` | character varying(64) | yes |  |  |  |
| 6 | `source_item_id` | character varying(256) | yes |  |  |  |
| 7 | `request` | jsonb | no |  |  |  |
| 8 | `result` | jsonb | yes |  |  |  |
| 9 | `error` | character varying(512) | yes |  |  |  |
| 10 | `attempts` | integer | no | 0 |  |  |
| 11 | `created_at` | timestamp with time zone | no |  |  |  |
| 12 | `started_at` | timestamp with time zone | yes |  |  |  |
| 13 | `completed_at` | timestamp with time zone | yes |  |  |  |

**Primary key:** (`id`)

**Unique constraints**

- `jobs_job_id_key`: (`job_id`)

**Indexes**

- `jobs_pkey` (primary): `CREATE UNIQUE INDEX jobs_pkey ON distill.jobs USING btree (id)`
- `ix_quant_distill_jobs_job_id`: `CREATE INDEX ix_quant_distill_jobs_job_id ON distill.jobs USING btree (job_id)`
- `ix_quant_distill_jobs_queued`: `CREATE INDEX ix_quant_distill_jobs_queued ON distill.jobs USING btree (id) WHERE ((status)::text = 'queued'::text)`
- `ix_quant_distill_jobs_source_item`: `CREATE INDEX ix_quant_distill_jobs_source_item ON distill.jobs USING btree (source, source_item_id)`
- `jobs_job_id_key` (unique): `CREATE UNIQUE INDEX jobs_job_id_key ON distill.jobs USING btree (job_id)`

**Sample rows (up to 5)**

| `id` | `job_id` | `endpoint` | `status` | `source` | `source_item_id` | `request` | `result` | `error` | `attempts` | `created_at` | `started_at` | `completed_at` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26 | 99409477-24e7-4058-8264-236d311a8902 | /v1/process | succeeded | quant_cnbc | CNBC_20260707_080000_Squawk_Box_Europe | {"text": "ayr less? like, i've forgiven him for what he's done, but i can't c... | {"source": {"source": "quant_cnbc", "observed_at": "2026-07-07T08:00:00Z", "s... | NULL | 2 | 2026-08-16 16:46:57.081891+09:00 | 2026-08-16 16:49:42.128634+09:00 | 2026-08-16 16:53:26.201022+09:00 |
| 1984 | 90556a86-8a06-404d-829c-8e8f60c9c6d6 | /v1/process | succeeded | quant_reddit | t3_1w7jbxx | {"text": "I basically focus on the Magnificent 7 stocks. In my opinion, these... | {"source": {"source": "quant_reddit", "observed_at": "2026-09-04T22:43:09.104... | NULL | 1 | 2026-09-05 08:37:40.972213+09:00 | 2026-09-05 08:37:42.047220+09:00 | 2026-09-05 08:38:26.307197+09:00 |
| 1 | 109ac66c-a32e-4ad5-8805-fd3b85160b40 | /v1/process | succeeded | quant_cnbc | CNBC_20260702_080000_Squawk_Box_Europe | {"text": "i think so. i think it finally hit him, and it hit me, like, this g... | {"source": {"source": "quant_cnbc", "observed_at": "2026-07-02T08:00:00Z", "s... | NULL | 1 | 2026-08-16 14:49:48.174875+09:00 | 2026-08-16 14:49:49.421261+09:00 | 2026-08-16 14:54:20.408006+09:00 |
| 27 | af4806a2-f854-45a9-8e49-96f7a1412af0 | /v1/process | succeeded | quant_cnbc | CNBC_20260707_170000_The_Exchange | {"text": ">> toast is about to take out its 200 day moving average to the ups... | {"source": {"source": "quant_cnbc", "observed_at": "2026-07-07T17:00:00Z", "s... | NULL | 1 | 2026-08-16 20:49:24.799409+09:00 | 2026-08-16 20:49:26.167572+09:00 | 2026-08-16 20:54:15.804355+09:00 |
| 2 | 3a31638e-9fc4-4975-afb4-b114de6f34a9 | /v1/process | succeeded | youtube | CicABLgWtA0 | {"text": "Just curious, why have Keith trade any\ncapital at all? Why not hav... | {"source": {"source": "youtube", "observed_at": "2026-08-14T22:17:27Z", "sour... | NULL | 1 | 2026-08-16 14:49:48.218414+09:00 | 2026-08-16 14:54:20.410127+09:00 | 2026-08-16 14:55:57.500021+09:00 |

#### `distill.run_metrics` — table

| Property | Value |
|---|---|
| Approx. rows | 2,942 |
| Exact rows | 3,157 |
| Total size | 1.2 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('distill.run_metrics_id_seq'::regclass) | PK |  |
| 2 | `request_id` | character varying(36) | no |  |  |  |
| 3 | `endpoint` | character varying(32) | no |  |  |  |
| 4 | `source` | character varying(64) | yes |  |  |  |
| 5 | `source_item_id` | character varying(256) | yes |  |  |  |
| 6 | `model` | character varying(128) | no |  |  |  |
| 7 | `distill_prompt_version` | character varying(64) | yes |  |  |  |
| 8 | `sentiment_prompt_version` | character varying(64) | yes |  |  |  |
| 9 | `entity_prompt_version` | character varying(64) | yes |  |  |  |
| 10 | `started_at` | timestamp with time zone | no |  |  |  |
| 11 | `completed_at` | timestamp with time zone | no |  |  |  |
| 12 | `duration_ms` | integer | no |  |  |  |
| 13 | `input_chars` | integer | no |  |  |  |
| 14 | `output_chars` | integer | no |  |  |  |
| 15 | `token_usage` | jsonb | no |  |  |  |
| 16 | `status` | character varying(16) | no |  |  |  |
| 17 | `error_type` | character varying(128) | yes |  |  |  |

**Primary key:** (`id`)

**Indexes**

- `run_metrics_pkey` (primary): `CREATE UNIQUE INDEX run_metrics_pkey ON distill.run_metrics USING btree (id)`
- `ix_quant_distill_run_metrics_request_id`: `CREATE INDEX ix_quant_distill_run_metrics_request_id ON distill.run_metrics USING btree (request_id)`

**Sample rows (up to 5)**

| `id` | `request_id` | `endpoint` | `source` | `source_item_id` | `model` | `distill_prompt_version` | `sentiment_prompt_version` | `entity_prompt_version` | `started_at` | `completed_at` | `duration_ms` | `input_chars` | `output_chars` | `token_usage` | `status` | `error_type` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | a061a80f-59cf-469c-9bd9-4ade141a2a2a | /v1/process | youtube | o03XPVQY0PI | phi4 | v1 | v1 | v1 | 2026-08-16 12:49:01.218674+09:00 | 2026-08-16 12:53:12.811000+09:00 | 251592 | 14384 | 10931 | {"total_tokens": 11968, "prompt_tokens": 7933, "completion_tokens": 4035} | succeeded | NULL |
| 2 | 0ee0cbfc-10f9-42b8-a5ee-7afd22259e33 | /v1/process | quant_cnbc | CNBC_20260706_170000_The_Exchange | phi4 | v1 | v1 | v1 | 2026-08-16 12:49:04.801444+09:00 | 2026-08-16 13:00:42.432668+09:00 | 697631 | 54398 | 25064 | {"total_tokens": 33851, "prompt_tokens": 25298, "completion_tokens": 8553} | succeeded | NULL |
| 3 | 16d577a7-c1fa-42b7-984a-4a27e38f6686 | /v1/process | youtube | CH_2lD7PASk | phi4 | v1 | v1 | v1 | 2026-08-16 12:53:12.832067+09:00 | 2026-08-16 13:04:31.818669+09:00 | 678986 | 14384 | 11117 | {"total_tokens": 12785, "prompt_tokens": 8505, "completion_tokens": 4280} | succeeded | NULL |
| 4 | 70bbed88-6e5a-41e3-90fd-7944163154eb | /v1/process | quant_cnbc | CNBC_20260720_180000_Power_Lunch | phi4 | v1 | v1 | v1 | 2026-08-16 12:52:04.847558+09:00 | 2026-08-16 13:10:09.141049+09:00 | 1084293 | 52938 | 21313 | {"total_tokens": 31106, "prompt_tokens": 23505, "completion_tokens": 7601} | succeeded | NULL |
| 5 | 501ef143-061c-43e7-ae22-2e66f77eefad | /v1/process | youtube | 70W5_4dpPkw | phi4 | v1 | v1 | v1 | 2026-08-16 13:04:31.827414+09:00 | 2026-08-16 13:13:53.007010+09:00 | 561179 | 11509 | 8044 | {"total_tokens": 7521, "prompt_tokens": 4826, "completion_tokens": 2695} | succeeded | NULL |

## Schema `execution`

### Tables

#### `execution.alembic_version_quant_execution` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `version_num` | character varying(32) | no |  | PK |  |

**Primary key:** (`version_num`)

**Indexes**

- `alembic_version_quant_execution_pkc` (primary): `CREATE UNIQUE INDEX alembic_version_quant_execution_pkc ON execution.alembic_version_quant_execution USING btree (version_num)`

**Sample rows (up to 5)**

| `version_num` |
|---|
| 0003_create_daily_pnl |

#### `execution.daily_pnl` — table

| Property | Value |
|---|---|
| Exact rows | 37 |
| Total size | 72.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | uuid | no |  | PK |  |
| 2 | `trade_date` | date | no |  |  |  |
| 3 | `execution_mode` | character varying(8) | no |  |  |  |
| 4 | `is_paper` | boolean | no |  |  |  |
| 5 | `total_trades` | integer | no |  |  |  |
| 6 | `winning_trades` | integer | no |  |  |  |
| 7 | `losing_trades` | integer | no |  |  |  |
| 8 | `breakeven_trades` | integer | no |  |  |  |
| 9 | `symbols_traded` | integer | no |  |  |  |
| 10 | `realized_pnl` | numeric(20,8) | no |  |  |  |
| 11 | `amount_invested` | numeric(20,8) | no |  |  |  |
| 12 | `gross_proceeds` | numeric(20,8) | no |  |  |  |
| 13 | `win_rate` | numeric(20,8) | no |  |  |  |
| 14 | `return_pct` | numeric(20,8) | no |  |  |  |
| 15 | `average_win` | numeric(20,8) | no |  |  |  |
| 16 | `average_loss` | numeric(20,8) | no |  |  |  |
| 17 | `largest_win` | numeric(20,8) | no |  |  |  |
| 18 | `largest_loss` | numeric(20,8) | no |  |  |  |
| 19 | `currency` | character(3) | no |  |  |  |
| 20 | `created_at` | timestamp with time zone | no | now() |  |  |
| 21 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Unique constraints**

- `uq_daily_pnl_date_mode`: (`trade_date`, `is_paper`)

**Indexes**

- `daily_pnl_pkey` (primary): `CREATE UNIQUE INDEX daily_pnl_pkey ON execution.daily_pnl USING btree (id)`
- `idx_daily_pnl_is_paper`: `CREATE INDEX idx_daily_pnl_is_paper ON execution.daily_pnl USING btree (is_paper)`
- `idx_daily_pnl_trade_date`: `CREATE INDEX idx_daily_pnl_trade_date ON execution.daily_pnl USING btree (trade_date)`
- `uq_daily_pnl_date_mode` (unique): `CREATE UNIQUE INDEX uq_daily_pnl_date_mode ON execution.daily_pnl USING btree (trade_date, is_paper)`

**Sample rows (up to 5)**

| `id` | `trade_date` | `execution_mode` | `is_paper` | `total_trades` | `winning_trades` | `losing_trades` | `breakeven_trades` | `symbols_traded` | `realized_pnl` | `amount_invested` | `gross_proceeds` | `win_rate` | `return_pct` | `average_win` | `average_loss` | `largest_win` | `largest_loss` | `currency` | `created_at` | `updated_at` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bb851d13-3779-47b8-b4fb-99b00ceae8f0 | 2026-08-30 | live | False | 0 | 0 | 0 | 0 | 0 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | USD | 2026-08-30 15:17:22.642952+09:00 | 2026-08-30 15:17:22.642952+09:00 |
| 39ae4d05-6121-4145-9633-b517c8d101a7 | 2026-08-30 | paper | True | 10 | 6 | 3 | 1 | 10 | 33.35677172 | 10000.00000111 | 10033.35677283 | 60.00000000 | 0.33356772 | 20.06947952 | -29.02003513 | 52.45872930 | -47.79015451 | USD | 2026-08-30 15:17:22.636131+09:00 | 2026-08-30 23:10:48.052203+09:00 |
| ee90ce62-3a6c-41da-9bec-6762978fa796 | 2026-08-31 | live | False | 0 | 0 | 0 | 0 | 0 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | USD | 2026-08-31 16:09:50.891609+09:00 | 2026-08-31 16:09:50.891609+09:00 |
| 171b9e49-881f-413e-b93f-7e8516c3ea55 | 2026-08-31 | paper | True | 0 | 0 | 0 | 0 | 0 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | USD | 2026-08-31 23:09:50.912048+09:00 | 2026-08-31 23:09:50.912048+09:00 |
| e74705c6-78dd-4dd4-b763-57d266b5e930 | 2026-09-01 | live | False | 0 | 0 | 0 | 0 | 0 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | 0E-8 | USD | 2026-09-01 16:09:50.938217+09:00 | 2026-09-01 16:09:50.938217+09:00 |

#### `execution.trades` — table

| Property | Value |
|---|---|
| Approx. rows | 126 |
| Exact rows | 142 |
| Total size | 224.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | uuid | no |  | PK |  |
| 2 | `execution_mode` | character varying(8) | no |  |  |  |
| 3 | `is_paper` | boolean | no |  |  |  |
| 4 | `symbol` | character varying(16) | no |  |  |  |
| 5 | `side` | character varying(8) | no |  |  |  |
| 6 | `position_type` | character varying(8) | no |  |  |  |
| 7 | `target_buy_price` | numeric(20,8) | no |  |  |  |
| 8 | `trigger_price` | numeric(20,8) | no |  |  |  |
| 9 | `quantity` | numeric(20,8) | no |  |  |  |
| 10 | `notional` | numeric(20,8) | no |  |  |  |
| 11 | `currency` | character(3) | no |  |  |  |
| 12 | `status` | character varying(24) | no |  |  |  |
| 13 | `broker` | character varying(16) | no |  |  |  |
| 14 | `broker_order_id` | character varying(64) | yes |  |  |  |
| 15 | `filled_quantity` | numeric(20,8) | yes |  |  |  |
| 16 | `filled_avg_price` | numeric(20,8) | yes |  |  |  |
| 17 | `cash_hold_id` | uuid | yes |  |  |  |
| 18 | `source_query_id` | character varying(64) | yes |  |  |  |
| 19 | `trigger_reason` | character varying(255) | yes |  |  |  |
| 20 | `idempotency_key` | character varying(200) | no |  |  |  |
| 21 | `kafka_topic` | character varying(128) | yes |  |  |  |
| 22 | `kafka_partition` | integer | yes |  |  |  |
| 23 | `kafka_offset` | bigint | yes |  |  |  |
| 24 | `error_code` | character varying(64) | yes |  |  |  |
| 25 | `error_detail` | text | yes |  |  |  |
| 26 | `created_at` | timestamp with time zone | no | now() |  |  |
| 27 | `submitted_at` | timestamp with time zone | yes |  |  |  |
| 28 | `filled_at` | timestamp with time zone | yes |  |  |  |
| 29 | `updated_at` | timestamp with time zone | no | now() |  |  |
| 30 | `target_sell_price` | numeric(20,8) | yes |  |  |  |
| 31 | `exit_broker_order_id` | character varying(64) | yes |  |  |  |
| 32 | `exit_filled_quantity` | numeric(20,8) | yes |  |  |  |
| 33 | `exit_filled_avg_price` | numeric(20,8) | yes |  |  |  |
| 34 | `exit_reason` | character varying(16) | yes |  |  |  |
| 35 | `exit_submitted_at` | timestamp with time zone | yes |  |  |  |
| 36 | `closed_at` | timestamp with time zone | yes |  |  |  |

**Primary key:** (`id`)

**Indexes**

- `trades_pkey` (primary): `CREATE UNIQUE INDEX trades_pkey ON execution.trades USING btree (id)`
- `idx_trades_created_at`: `CREATE INDEX idx_trades_created_at ON execution.trades USING btree (created_at)`
- `idx_trades_is_paper`: `CREATE INDEX idx_trades_is_paper ON execution.trades USING btree (is_paper)`
- `idx_trades_status`: `CREATE INDEX idx_trades_status ON execution.trades USING btree (status)`
- `idx_trades_symbol`: `CREATE INDEX idx_trades_symbol ON execution.trades USING btree (symbol)`
- `uq_trades_idempotency_key` (unique): `CREATE UNIQUE INDEX uq_trades_idempotency_key ON execution.trades USING btree (idempotency_key)`

**Sample rows (up to 5)**

| `id` | `execution_mode` | `is_paper` | `symbol` | `side` | `position_type` | `target_buy_price` | `trigger_price` | `quantity` | `notional` | `currency` | `status` | `broker` | `broker_order_id` | `filled_quantity` | `filled_avg_price` | `cash_hold_id` | `source_query_id` | `trigger_reason` | `idempotency_key` | `kafka_topic` | `kafka_partition` | `kafka_offset` | `error_code` | `error_detail` | `created_at` | `submitted_at` | `filled_at` | `updated_at` | `target_sell_price` | `exit_broker_order_id` | `exit_filled_quantity` | `exit_filled_avg_price` | `exit_reason` | `exit_submitted_at` | `closed_at` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fa6dab7c-35f3-4750-9a93-be09d7ad55bb | paper | True | ZTS | BUY | LONG | 75.93620000 | 75.85500300 | 13.00000000 | 986.11503900 | USD | CLOSED | paper | NULL | 13.00000000 | 75.85500300 | NULL | long_term_momentum_short_term_pullback | Long Term Momentum Short Term Pullback | paper:ZTS:Long Term Momentum Short Term Pullback:2026-08-31 | paper-ticks | 0 | 119112 | NULL | NULL | 2026-09-01 12:15:26.509866+09:00 | NULL | 2026-09-01 12:15:26.509014+09:00 | 2026-09-01 12:21:46.540842+09:00 | 76.69560000 | NULL | 13.00000000 | 76.79989600 | TARGET_PRICE | 2026-09-01 12:21:46.539726+09:00 | 2026-09-01 12:21:46.539726+09:00 |
| 4b7d07e7-af10-45df-bfb0-d7d48d0085f7 | paper | True | LYV | BUY | LONG | 179.95600000 | 179.88000500 | 5.00000000 | 899.40002500 | USD | CLOSED | paper | NULL | 5.00000000 | 179.88000500 | NULL | long_term_momentum_short_term_pullback | Long Term Momentum Short Term Pullback | paper:LYV:Long Term Momentum Short Term Pullback:2026-08-31 | paper-ticks | 2 | 133137 | NULL | NULL | 2026-09-01 12:25:04.822932+09:00 | NULL | 2026-09-01 12:25:04.822109+09:00 | 2026-09-01 23:04:22.240788+09:00 | 181.75560000 | NULL | 5.00000000 | 179.88999900 | MARKET_CLOSE | 2026-09-01 23:04:22.239471+09:00 | 2026-09-01 23:04:22.239471+09:00 |
| a4a8c8bb-52ac-4ed5-8c55-4f2fce33121f | paper | True | URG | BUY | LONG | 1.35020000 | 1.35000000 | 740.00000000 | 999.00000000 | USD | CLOSED | paper | NULL | 740.00000000 | 1.35000000 | NULL | long_term_momentum_short_term_pullback | Long Term Momentum Short Term Pullback | paper:URG:Long Term Momentum Short Term Pullback:2026-09-02 | paper-ticks | 0 | 159981 | NULL | NULL | 2026-09-03 14:02:23.644379+09:00 | NULL | 2026-09-03 14:02:23.643329+09:00 | 2026-09-03 14:03:00.568846+09:00 | 1.36370000 | NULL | 740.00000000 | 1.36400000 | TARGET_PRICE | 2026-09-03 14:03:00.567073+09:00 | 2026-09-03 14:03:00.567073+09:00 |
| fb01b6c1-1eb7-4ce7-818b-80e78b719188 | paper | True | CCJ | BUY | LONG | 96.14400000 | 96.13999900 | 10.00000000 | 961.39999000 | USD | CLOSED | paper | NULL | 10.00000000 | 96.13999900 | NULL | long_term_momentum_short_term_pullback | Long Term Momentum Short Term Pullback | paper:CCJ:Long Term Momentum Short Term Pullback:2026-09-01:r1 | paper-ticks | 1 | 132865 | NULL | NULL | 2026-09-03 14:00:45.329146+09:00 | NULL | 2026-09-03 14:00:45.328222+09:00 | 2026-09-03 14:07:59.182957+09:00 | 97.10540000 | NULL | 10.00000000 | 97.23000300 | TARGET_PRICE | 2026-09-03 14:07:59.181549+09:00 | 2026-09-03 14:07:59.181549+09:00 |
| 808edf3e-d435-4bc6-aaa1-58f33a077d2f | paper | True | CCJ | BUY | LONG | 96.14400000 | 95.44000200 | 10.00000000 | 954.40002000 | USD | CLOSED | paper | NULL | 10.00000000 | 95.44000200 | NULL | long_term_momentum_short_term_pullback | Long Term Momentum Short Term Pullback | paper:CCJ:Long Term Momentum Short Term Pullback:2026-09-02 | paper-ticks | 1 | 132970 | NULL | NULL | 2026-09-03 14:03:03.791819+09:00 | NULL | 2026-09-03 14:03:03.790936+09:00 | 2026-09-03 14:07:59.182957+09:00 | 97.10540000 | NULL | 10.00000000 | 97.23000300 | TARGET_PRICE | 2026-09-03 14:07:59.181752+09:00 | 2026-09-03 14:07:59.181752+09:00 |

## Schema `finbert`

### Sequences

| Name | Type | Start | Min | Max | Increment |
|---|---|--:|--:|--:|--:|
| `sentiment_requests_id_seq` | integer | 1 | 1 | 2147483647 | 1 |

### Tables

#### `finbert.sentiment_requests` — table

| Property | Value |
|---|---|
| Exact rows | 0 |
| Total size | 40.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | integer | no | nextval('finbert.sentiment_requests_id_seq'::regclass) | PK |  |
| 2 | `request_id` | character varying(255) | yes |  |  |  |
| 3 | `source` | character varying(255) | yes |  |  |  |
| 4 | `model` | character varying(255) | no |  |  |  |
| 5 | `text` | text | no |  |  |  |
| 6 | `sentiment` | character varying(64) | no |  |  |  |
| 7 | `confidence` | double precision | no |  |  |  |
| 8 | `score` | integer | no |  |  |  |
| 9 | `response_payload` | text | no |  |  |  |
| 10 | `created_at` | timestamp with time zone | no |  |  |  |

**Primary key:** (`id`)

**Indexes**

- `sentiment_requests_pkey` (primary): `CREATE UNIQUE INDEX sentiment_requests_pkey ON finbert.sentiment_requests USING btree (id)`
- `ix_finbert_sentiment_requests_request_id`: `CREATE INDEX ix_finbert_sentiment_requests_request_id ON finbert.sentiment_requests USING btree (request_id)`
- `ix_finbert_sentiment_requests_sentiment`: `CREATE INDEX ix_finbert_sentiment_requests_sentiment ON finbert.sentiment_requests USING btree (sentiment)`
- `ix_finbert_sentiment_requests_source`: `CREATE INDEX ix_finbert_sentiment_requests_source ON finbert.sentiment_requests USING btree (source)`

**Sample rows (up to 5)**

_No rows or not selectable._

## Schema `indicators`

### Sequences

| Name | Type | Start | Min | Max | Increment |
|---|---|--:|--:|--:|--:|
| `indicator_definitions_id_seq` | integer | 1 | 1 | 2147483647 | 1 |
| `indicator_runs_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `indicator_values_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |

### Foreign key relationships

- `indicators.indicator_values` (`indicator_run_id`) → `indicators.indicator_runs` (`id`)

### Tables

#### `indicators.alembic_version_indicators` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `version_num` | character varying(32) | no |  | PK |  |

**Primary key:** (`version_num`)

**Indexes**

- `alembic_version_indicators_pkc` (primary): `CREATE UNIQUE INDEX alembic_version_indicators_pkc ON indicators.alembic_version_indicators USING btree (version_num)`

**Sample rows (up to 5)**

| `version_num` |
|---|
| 0005_indicator_categories |

#### `indicators.indicator_categories` — table

| Property | Value |
|---|---|
| Approx. rows | 65 |
| Exact rows | 65 |
| Total size | 48.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `code` | text | no |  | PK |  |
| 2 | `category` | text | no |  |  |  |
| 3 | `created_at` | timestamp with time zone | no | now() |  |  |
| 4 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`code`)

**Indexes**

- `indicator_categories_pkey` (primary): `CREATE UNIQUE INDEX indicator_categories_pkey ON indicators.indicator_categories USING btree (code)`
- `ix_indicator_categories_category`: `CREATE INDEX ix_indicator_categories_category ON indicators.indicator_categories USING btree (category)`

**Sample rows (up to 5)**

| `code` | `category` | `created_at` | `updated_at` |
|---|---|---|---|
| sma_10 | moving_average | 2026-08-22 15:49:11.888677+09:00 | 2026-08-22 15:49:11.888677+09:00 |
| sma_20 | moving_average | 2026-08-22 15:49:11.888677+09:00 | 2026-08-22 15:49:11.888677+09:00 |
| sma_50 | moving_average | 2026-08-22 15:49:11.888677+09:00 | 2026-08-22 15:49:11.888677+09:00 |
| sma_100 | moving_average | 2026-08-22 15:49:11.888677+09:00 | 2026-08-22 15:49:11.888677+09:00 |
| sma_200 | moving_average | 2026-08-22 15:49:11.888677+09:00 | 2026-08-22 15:49:11.888677+09:00 |

#### `indicators.indicator_definitions` — table

| Property | Value |
|---|---|
| Approx. rows | 65 |
| Exact rows | 65 |
| Total size | 104.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | integer | no | nextval('indicators.indicator_definitions_id_seq'::regclass) | PK |  |
| 2 | `code` | text | no |  |  |  |
| 3 | `version` | text | no |  |  |  |
| 4 | `display_name` | text | no |  |  |  |
| 5 | `active` | boolean | no | true |  |  |
| 6 | `input_series` | text | yes |  |  |  |
| 7 | `outputs` | json | yes |  |  |  |
| 8 | `params` | json | yes |  |  |  |
| 9 | `min_periods` | integer | yes |  |  |  |
| 10 | `description` | text | yes |  |  |  |
| 11 | `created_at` | timestamp with time zone | no | now() |  |  |
| 12 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Unique constraints**

- `uq_indicator_definitions_code_version`: (`code`, `version`)

**Indexes**

- `indicator_definitions_pkey` (primary): `CREATE UNIQUE INDEX indicator_definitions_pkey ON indicators.indicator_definitions USING btree (id)`
- `uq_indicator_definitions_code_version` (unique): `CREATE UNIQUE INDEX uq_indicator_definitions_code_version ON indicators.indicator_definitions USING btree (code, version)`

**Sample rows (up to 5)**

| `id` | `code` | `version` | `display_name` | `active` | `input_series` | `outputs` | `params` | `min_periods` | `description` | `created_at` | `updated_at` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 15 | adl | 1 | Accumulation/Distribution Line | True | hlcv | [] | {} | 1 | Cumulative money-flow volume (Chaikin A/D line). | 2026-07-31 16:48:48.392505+09:00 | 2026-09-18 10:00:00.042004+09:00 |
| 1 | adx_14 | 1 | ADX (14) | True | hlc | ["adx", "plus_di", "minus_di"] | {"period": 14} | 28 | Average Directional Index with +DI / -DI (Wilder, period 14). | 2026-07-31 15:44:31.308348+09:00 | 2026-09-18 10:00:00.042004+09:00 |
| 17 | ao | 1 | Awesome Oscillator (5, 34) | True | hl | [] | {"fast": 5, "slow": 34} | 34 | SMA(5) minus SMA(34) of the median price (high+low)/2. | 2026-07-31 16:48:48.392505+09:00 | 2026-09-18 10:00:00.042004+09:00 |
| 18 | aroon_25 | 1 | Aroon (25) | True | hl | ["aroon_up", "aroon_down", "oscillator"] | {"period": 25} | 26 | Aroon Up/Down and oscillator over a 25-bar lookback. | 2026-07-31 16:48:48.392505+09:00 | 2026-09-18 10:00:00.042004+09:00 |
| 2 | atr_14 | 1 | ATR (14) | True | hlc | [] | {"period": 14} | 14 | 14-day Average True Range (Wilder smoothing). | 2026-07-31 15:44:31.308348+09:00 | 2026-09-18 10:00:00.042004+09:00 |

#### `indicators.indicator_runs` — table

| Property | Value |
|---|---|
| Approx. rows | 46 |
| Exact rows | 46 |
| Total size | 1.1 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('indicators.indicator_runs_id_seq'::regclass) | PK |  |
| 2 | `status` | text | no | 'running'::text |  |  |
| 3 | `mode` | text | no |  |  |  |
| 4 | `adjustment_type` | text | no | 'unadjusted'::text |  |  |
| 5 | `requested_start_date` | date | yes |  |  |  |
| 6 | `requested_end_date` | date | yes |  |  |  |
| 7 | `symbols_requested` | integer | yes | 0 |  |  |
| 8 | `symbols_succeeded` | integer | yes | 0 |  |  |
| 9 | `symbols_failed` | integer | yes | 0 |  |  |
| 10 | `indicators_run` | integer | yes | 0 |  |  |
| 11 | `values_upserted` | integer | yes | 0 |  |  |
| 12 | `errors` | integer | yes | 0 |  |  |
| 13 | `error_message` | text | yes |  |  |  |
| 14 | `duration_seconds` | double precision | yes |  |  |  |
| 15 | `started_at` | timestamp with time zone | no | now() |  |  |
| 16 | `finished_at` | timestamp with time zone | yes |  |  |  |
| 17 | `heartbeat_at` | timestamp with time zone | yes | now() |  |  |

**Primary key:** (`id`)

**Indexes**

- `indicator_runs_pkey` (primary): `CREATE UNIQUE INDEX indicator_runs_pkey ON indicators.indicator_runs USING btree (id)`

**Sample rows (up to 5)**

| `id` | `status` | `mode` | `adjustment_type` | `requested_start_date` | `requested_end_date` | `symbols_requested` | `symbols_succeeded` | `symbols_failed` | `indicators_run` | `values_upserted` | `errors` | `error_message` | `duration_seconds` | `started_at` | `finished_at` | `heartbeat_at` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | completed | current | unadjusted | 2025-07-07 | 2026-08-11 | 12899 | 12897 | 2 | 57 | 1213650 | 2 | BRK.A: (psycopg.errors.NumericValueOutOfRange) numeric field overflow DETAIL:... | 232.72690693102777 | 2026-08-11 18:30:20.653798+09:00 | 2026-08-11 18:34:13.205549+09:00 | 2026-08-11 18:34:13.204888+09:00 |
| 39 | completed | current | unadjusted | 2025-08-04 | 2026-09-08 | 13080 | 13080 | 0 | 65 | 1944446 | 0 | NULL | 619.5051990635693 | 2026-09-09 10:00:00.474882+09:00 | 2026-09-09 10:10:19.557059+09:00 | 2026-09-09 10:10:19.555671+09:00 |
| 19 | completed | current | unadjusted | 2025-07-11 | 2026-08-15 | 12947 | 12945 | 2 | 57 | 1218836 | 2 | BRK.A: (psycopg.errors.NumericValueOutOfRange) numeric field overflow DETAIL:... | 273.0210641371086 | 2026-08-15 11:50:28.149940+09:00 | 2026-08-15 11:55:00.997507+09:00 | 2026-08-15 11:55:00.996879+09:00 |
| 6 | completed | current | unadjusted | 2025-06-29 | 2026-08-03 | 12853 | 12851 | 2 | 57 | 1206354 | 2 | BRK.A: (psycopg.errors.NumericValueOutOfRange) numeric field overflow DETAIL:... | 229.32056677294895 | 2026-08-03 17:59:25.923382+09:00 | 2026-08-03 18:03:15.083860+09:00 | 2026-08-03 18:03:15.083243+09:00 |
| 35 | completed | current | unadjusted | 2025-07-27 | 2026-08-31 | 13064 | 13064 | 0 | 65 | 1940608 | 0 | NULL | 505.7525281328708 | 2026-09-01 10:00:00.322958+09:00 | 2026-09-01 10:08:25.805397+09:00 | 2026-09-01 10:08:25.803750+09:00 |

#### `indicators.indicator_values` — table

| Property | Value |
|---|---|
| Approx. rows | 24,860,300 |
| Exact rows | 26,219,534 |
| Total size | 51.1 GB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('indicators.indicator_values_id_seq'::regclass) | PK |  |
| 2 | `symbol_id` | integer | no |  |  |  |
| 3 | `ticker` | text | no |  |  |  |
| 4 | `bar_date` | date | no |  |  |  |
| 5 | `indicator_code` | text | no |  |  |  |
| 6 | `indicator_version` | text | no |  |  |  |
| 7 | `adjustment_type` | text | no | 'unadjusted'::text |  |  |
| 8 | `value` | numeric(20,8) | yes |  |  |  |
| 10 | `indicator_run_id` | bigint | yes |  |  |  |
| 11 | `created_at` | timestamp with time zone | no | now() |  |  |
| 12 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `indicator_values_indicator_run_id_fkey`: (`indicator_run_id`) → `indicators.indicator_runs` (`id`)

**Unique constraints**

- `uq_indicator_values_symbol_date_code_ver_adj`: (`symbol_id`, `bar_date`, `indicator_code`, `indicator_version`, `adjustment_type`)

**Indexes**

- `indicator_values_pkey` (primary): `CREATE UNIQUE INDEX indicator_values_pkey ON indicators.indicator_values USING btree (id)`
- `ix_indicator_values_bar_date`: `CREATE INDEX ix_indicator_values_bar_date ON indicators.indicator_values USING btree (bar_date)`
- `ix_indicator_values_code_date`: `CREATE INDEX ix_indicator_values_code_date ON indicators.indicator_values USING btree (indicator_code, bar_date)`
- `ix_indicator_values_run_id`: `CREATE INDEX ix_indicator_values_run_id ON indicators.indicator_values USING btree (indicator_run_id)`
- `ix_indicator_values_ticker_date`: `CREATE INDEX ix_indicator_values_ticker_date ON indicators.indicator_values USING btree (ticker, bar_date)`
- `uq_indicator_values_symbol_date_code_ver_adj` (unique): `CREATE UNIQUE INDEX uq_indicator_values_symbol_date_code_ver_adj ON indicators.indicator_values USING btree (symbol_id, bar_date, indicator_code, indicator_version, adjustment_type)`

**Sample rows (up to 5)**

| `id` | `symbol_id` | `ticker` | `bar_date` | `indicator_code` | `indicator_version` | `adjustment_type` | `value` | `indicator_run_id` | `created_at` | `updated_at` |
|---|---|---|---|---|---|---|---|---|---|---|
| 414820929 | 6 | A | 2026-08-21 | adl | 1 | unadjusted | 4083149.85720838 | 28 | 2026-08-24 09:00:00.353407+09:00 | 2026-08-24 09:00:00.353407+09:00 |
| 414820930 | 6 | A | 2026-08-21 | adx_14_adx | 1 | unadjusted | 28.44507632 | 28 | 2026-08-24 09:00:00.353407+09:00 | 2026-08-24 09:00:00.353407+09:00 |
| 414820931 | 6 | A | 2026-08-21 | adx_14_plus_di | 1 | unadjusted | 35.34832976 | 28 | 2026-08-24 09:00:00.353407+09:00 | 2026-08-24 09:00:00.353407+09:00 |
| 414820932 | 6 | A | 2026-08-21 | adx_14_minus_di | 1 | unadjusted | 8.90744517 | 28 | 2026-08-24 09:00:00.353407+09:00 | 2026-08-24 09:00:00.353407+09:00 |
| 414820933 | 6 | A | 2026-08-21 | ao | 1 | unadjusted | 12.42061912 | 28 | 2026-08-24 09:00:00.353407+09:00 | 2026-08-24 09:00:00.353407+09:00 |

## Schema `momentum`

### Sequences

| Name | Type | Start | Min | Max | Increment |
|---|---|--:|--:|--:|--:|
| `daily_momentum_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `daily_price_changes_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `momentum_runs_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `signal_submissions_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |

### Foreign key relationships

- `momentum.daily_momentum` (`run_id`) → `momentum.momentum_runs` (`id`)
- `momentum.daily_price_changes` (`run_id`) → `momentum.momentum_runs` (`id`)
- `momentum.signal_submissions` (`run_id`) → `momentum.momentum_runs` (`id`)

### Tables

#### `momentum.alembic_version_momentum` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `version_num` | character varying(32) | no |  | PK |  |

**Primary key:** (`version_num`)

**Indexes**

- `alembic_version_momentum_pkc` (primary): `CREATE UNIQUE INDEX alembic_version_momentum_pkc ON momentum.alembic_version_momentum USING btree (version_num)`

**Sample rows (up to 5)**

| `version_num` |
|---|
| 0004 |

#### `momentum.daily_momentum` — table

| Property | Value |
|---|---|
| Approx. rows | 3,024,937 |
| Exact rows | 3,094,635 |
| Total size | 1.0 GB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('momentum.daily_momentum_id_seq'::regclass) | PK |  |
| 2 | `symbol_id` | integer | no |  |  |  |
| 3 | `ticker` | text | no |  |  |  |
| 4 | `bar_date` | date | no |  |  |  |
| 5 | `adjustment_type` | text | no | 'unadjusted'::text |  |  |
| 6 | `close` | numeric(18,6) | no |  |  |  |
| 7 | `close_5d_ago` | numeric(18,6) | yes |  |  |  |
| 8 | `close_15d_ago` | numeric(18,6) | yes |  |  |  |
| 9 | `close_30d_ago` | numeric(18,6) | yes |  |  |  |
| 10 | `momentum_5d` | numeric(18,6) | yes |  |  |  |
| 11 | `momentum_15d` | numeric(18,6) | yes |  |  |  |
| 12 | `momentum_30d` | numeric(18,6) | yes |  |  |  |
| 13 | `is_momentum_5d` | boolean | no | false |  |  |
| 14 | `is_momentum_15d` | boolean | no | false |  |  |
| 15 | `is_momentum_30d` | boolean | no | false |  |  |
| 16 | `is_momentum` | boolean | no | false |  |  |
| 17 | `momentum_rule` | text | no |  |  |  |
| 18 | `threshold_5d` | numeric(9,6) | no |  |  |  |
| 19 | `threshold_15d` | numeric(9,6) | no |  |  |  |
| 20 | `threshold_30d` | numeric(9,6) | no |  |  |  |
| 21 | `avg_daily_change_30d` | numeric(18,6) | yes |  |  |  |
| 22 | `median_daily_change_30d` | numeric(18,6) | yes |  |  |  |
| 23 | `min_daily_change_30d` | numeric(18,6) | yes |  |  |  |
| 24 | `max_daily_change_30d` | numeric(18,6) | yes |  |  |  |
| 25 | `floor_price_30d` | numeric(18,6) | yes |  |  |  |
| 26 | `ceiling_price_30d` | numeric(18,6) | yes |  |  |  |
| 27 | `bars_available` | integer | no |  |  |  |
| 28 | `run_id` | bigint | yes |  |  |  |
| 29 | `computed_at` | timestamp with time zone | no |  |  |  |
| 30 | `created_at` | timestamp with time zone | no | now() |  |  |
| 31 | `updated_at` | timestamp with time zone | no | now() |  |  |
| 32 | `momentum_5_15d` | numeric(18,6) | yes |  |  |  |
| 33 | `momentum_15_30d` | numeric(18,6) | yes |  |  |  |
| 34 | `is_momentum_5_15d` | boolean | no | false |  |  |
| 35 | `is_momentum_15_30d` | boolean | no | false |  |  |
| 36 | `threshold_5_15d` | numeric(9,6) | no | 0 |  |  |
| 37 | `threshold_15_30d` | numeric(9,6) | no | 0 |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `daily_momentum_run_id_fkey`: (`run_id`) → `momentum.momentum_runs` (`id`)

**Unique constraints**

- `uq_daily_momentum_symbol_date_adj`: (`symbol_id`, `bar_date`, `adjustment_type`)

**Indexes**

- `daily_momentum_pkey` (primary): `CREATE UNIQUE INDEX daily_momentum_pkey ON momentum.daily_momentum USING btree (id)`
- `ix_daily_momentum_bar_date`: `CREATE INDEX ix_daily_momentum_bar_date ON momentum.daily_momentum USING btree (bar_date)`
- `ix_daily_momentum_bar_date_is_momentum`: `CREATE INDEX ix_daily_momentum_bar_date_is_momentum ON momentum.daily_momentum USING btree (bar_date, is_momentum)`
- `ix_daily_momentum_is_momentum_bar_date`: `CREATE INDEX ix_daily_momentum_is_momentum_bar_date ON momentum.daily_momentum USING btree (is_momentum, bar_date)`
- `ix_daily_momentum_ticker_bar_date`: `CREATE INDEX ix_daily_momentum_ticker_bar_date ON momentum.daily_momentum USING btree (ticker, bar_date)`
- `uq_daily_momentum_symbol_date_adj` (unique): `CREATE UNIQUE INDEX uq_daily_momentum_symbol_date_adj ON momentum.daily_momentum USING btree (symbol_id, bar_date, adjustment_type)`

**Sample rows (up to 5)**

| `id` | `symbol_id` | `ticker` | `bar_date` | `adjustment_type` | `close` | `close_5d_ago` | `close_15d_ago` | `close_30d_ago` | `momentum_5d` | `momentum_15d` | `momentum_30d` | `is_momentum_5d` | `is_momentum_15d` | `is_momentum_30d` | `is_momentum` | `momentum_rule` | `threshold_5d` | `threshold_15d` | `threshold_30d` | `avg_daily_change_30d` | `median_daily_change_30d` | `min_daily_change_30d` | `max_daily_change_30d` | `floor_price_30d` | `ceiling_price_30d` | `bars_available` | `run_id` | `computed_at` | `created_at` | `updated_at` | `momentum_5_15d` | `momentum_15_30d` | `is_momentum_5_15d` | `is_momentum_15_30d` | `threshold_5_15d` | `threshold_15_30d` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1396402 | 518 | AMDY | 2025-10-08 | unadjusted | 10.580000 | 7.820000 | 7.760000 | 7.990000 | 35.294118 | 36.340206 | 32.415519 | True | True | True | True | ALL | 0.000000 | 0.000000 | 0.000000 | 1.024430 | 0.261276 | -5.979644 | 19.458763 | 7.390000 | 10.580000 | 31 | 217 | 2026-08-01 08:47:11.107116+09:00 | 2026-08-01 08:47:11.107191+09:00 | 2026-08-01 08:47:11.107191+09:00 | NULL | NULL | False | False | 0.000000 | 0.000000 |
| 6 | 7 | AA | 2026-07-27 | unadjusted | 44.080000 | 45.055000 | 52.140000 | 83.790000 | -2.164022 | -15.458381 | -47.392290 | False | False | False | False | ALL | 0.000000 | 0.000000 | 0.000000 | -2.031161 | -1.768875 | -10.772720 | 6.186753 | 43.480000 | 83.790000 | 31 | 409 | 2026-08-01 09:29:40.989215+09:00 | 2026-07-28 15:38:28.287583+09:00 | 2026-08-01 09:29:40.989321+09:00 | NULL | NULL | False | False | 0.000000 | 0.000000 |
| 7 | 8 | AAA | 2026-07-27 | unadjusted | 24.980000 | 24.935000 | 24.900000 | 25.025000 | 0.180469 | 0.321285 | -0.179820 | True | True | False | False | ALL | 0.000000 | 0.000000 | 0.000000 | -0.005828 | -0.010020 | -0.360144 | 0.421687 | 24.900000 | 25.040000 | 31 | 409 | 2026-08-01 09:29:40.990416+09:00 | 2026-07-28 15:38:28.288719+09:00 | 2026-08-01 09:29:40.990502+09:00 | NULL | NULL | False | False | 0.000000 | 0.000000 |
| 8 | 9 | AAAA | 2026-07-27 | unadjusted | 29.873200 | 29.970000 | 30.445000 | 30.870000 | -0.322990 | -1.878141 | -3.229025 | False | False | False | False | ALL | 0.000000 | 0.000000 | 0.000000 | -0.105076 | -0.133844 | -2.623575 | 2.291366 | 29.593700 | 30.870000 | 31 | 409 | 2026-08-01 09:29:40.991409+09:00 | 2026-07-28 15:38:28.289897+09:00 | 2026-08-01 09:29:40.991486+09:00 | NULL | NULL | False | False | 0.000000 | 0.000000 |
| 9 | 10 | AAAC | 2026-07-27 | unadjusted | 20.075000 | 20.060000 | 20.095000 | 20.015000 | 0.074776 | -0.099527 | 0.299775 | True | False | True | False | ALL | 0.000000 | 0.000000 | 0.000000 | 0.010015 | 0.000000 | -0.398208 | 0.149514 | 20.010000 | 20.095000 | 31 | 409 | 2026-08-01 09:29:40.992383+09:00 | 2026-07-28 15:38:28.291357+09:00 | 2026-08-01 09:29:40.992459+09:00 | NULL | NULL | False | False | 0.000000 | 0.000000 |

#### `momentum.daily_price_changes` — table

| Property | Value |
|---|---|
| Approx. rows | 2,668,487 |
| Exact rows | 2,679,266 |
| Total size | 776.4 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('momentum.daily_price_changes_id_seq'::regclass) | PK |  |
| 2 | `symbol_id` | integer | no |  |  |  |
| 3 | `ticker` | text | no |  |  |  |
| 4 | `bar_date` | date | no |  |  |  |
| 5 | `adjustment_type` | text | no | 'unadjusted'::text |  |  |
| 6 | `close` | numeric(18,6) | no |  |  |  |
| 7 | `prev_close` | numeric(18,6) | no |  |  |  |
| 8 | `close_change_amount` | numeric(18,6) | no |  |  |  |
| 9 | `close_change_percent` | numeric(18,6) | yes |  |  |  |
| 10 | `high` | numeric(18,6) | no |  |  |  |
| 11 | `low` | numeric(18,6) | no |  |  |  |
| 12 | `intraday_change_amount` | numeric(18,6) | no |  |  |  |
| 13 | `intraday_change_percent` | numeric(18,6) | yes |  |  |  |
| 14 | `run_id` | bigint | yes |  |  |  |
| 15 | `computed_at` | timestamp with time zone | no |  |  |  |
| 16 | `created_at` | timestamp with time zone | no | now() |  |  |
| 17 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `daily_price_changes_run_id_fkey`: (`run_id`) → `momentum.momentum_runs` (`id`)

**Unique constraints**

- `uq_daily_price_changes_symbol_date_adj`: (`symbol_id`, `bar_date`, `adjustment_type`)

**Indexes**

- `daily_price_changes_pkey` (primary): `CREATE UNIQUE INDEX daily_price_changes_pkey ON momentum.daily_price_changes USING btree (id)`
- `ix_daily_price_changes_bar_date`: `CREATE INDEX ix_daily_price_changes_bar_date ON momentum.daily_price_changes USING btree (bar_date)`
- `ix_daily_price_changes_ticker_bar_date`: `CREATE INDEX ix_daily_price_changes_ticker_bar_date ON momentum.daily_price_changes USING btree (ticker, bar_date)`
- `uq_daily_price_changes_symbol_date_adj` (unique): `CREATE UNIQUE INDEX uq_daily_price_changes_symbol_date_adj ON momentum.daily_price_changes USING btree (symbol_id, bar_date, adjustment_type)`

**Sample rows (up to 5)**

| `id` | `symbol_id` | `ticker` | `bar_date` | `adjustment_type` | `close` | `prev_close` | `close_change_amount` | `close_change_percent` | `high` | `low` | `intraday_change_amount` | `intraday_change_percent` | `run_id` | `computed_at` | `created_at` | `updated_at` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1475744 | 8315 | ONMD | 2025-10-08 | unadjusted | 2.300000 | 2.600000 | -0.300000 | -11.538462 | 2.880000 | 2.130000 | 0.750000 | 35.211268 | 217 | 2026-08-01 08:47:18.097043+09:00 | 2026-08-01 08:47:18.097171+09:00 | 2026-08-01 08:47:18.097171+09:00 |
| 3 | 6 | A | 2026-07-27 | unadjusted | 137.890000 | 138.570000 | -0.680000 | -0.490727 | 139.060000 | 136.140000 | 2.920000 | 2.144851 | 409 | 2026-08-01 09:29:40.987239+09:00 | 2026-07-28 15:38:28.285865+09:00 | 2026-08-01 09:29:40.987306+09:00 |
| 6 | 9 | AAAA | 2026-07-27 | unadjusted | 29.873200 | 29.826000 | 0.047200 | 0.158251 | 30.030100 | 29.755000 | 0.275100 | 0.924550 | 409 | 2026-08-01 09:29:40.990910+09:00 | 2026-07-28 15:38:28.289298+09:00 | 2026-08-01 09:29:40.990983+09:00 |
| 7 | 10 | AAAC | 2026-07-27 | unadjusted | 20.075000 | 20.075000 | 0.000000 | 0.000000 | 20.075000 | 20.075000 | 0.000000 | 0.000000 | 409 | 2026-08-01 09:29:40.991884+09:00 | 2026-07-28 15:38:28.290823+09:00 | 2026-08-01 09:29:40.991953+09:00 |
| 8 | 11 | AAAD | 2026-07-27 | unadjusted | 49.893100 | 49.788000 | 0.105100 | 0.211095 | 49.893100 | 49.893100 | 0.000000 | 0.000000 | 409 | 2026-08-01 09:29:40.992862+09:00 | 2026-07-28 15:38:28.291839+09:00 | 2026-08-01 09:29:40.992932+09:00 |

#### `momentum.momentum_runs` — table

| Property | Value |
|---|---|
| Approx. rows | 416 |
| Exact rows | 446 |
| Total size | 136.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('momentum.momentum_runs_id_seq'::regclass) | PK |  |
| 2 | `run_date` | date | no |  |  |  |
| 3 | `as_of_bar_date` | date | no |  |  |  |
| 4 | `adjustment_type` | text | no |  |  |  |
| 5 | `momentum_rule` | text | no |  |  |  |
| 6 | `threshold_5d` | numeric(9,6) | yes |  |  |  |
| 7 | `threshold_15d` | numeric(9,6) | yes |  |  |  |
| 8 | `threshold_30d` | numeric(9,6) | yes |  |  |  |
| 9 | `status` | text | no | 'running'::text |  |  |
| 10 | `symbols_requested` | integer | yes | 0 |  |  |
| 11 | `symbols_computed` | integer | yes | 0 |  |  |
| 12 | `symbols_skipped` | integer | yes | 0 |  |  |
| 13 | `symbols_failed` | integer | yes | 0 |  |  |
| 14 | `momentum_flagged` | integer | yes | 0 |  |  |
| 15 | `signals_submitted` | integer | yes | 0 |  |  |
| 16 | `signals_accepted` | integer | yes | 0 |  |  |
| 17 | `signals_duplicate` | integer | yes | 0 |  |  |
| 18 | `signals_unresolved` | integer | yes | 0 |  |  |
| 19 | `signals_failed` | integer | yes | 0 |  |  |
| 20 | `error_message` | text | yes |  |  |  |
| 21 | `duration_seconds` | double precision | yes |  |  |  |
| 22 | `started_at` | timestamp with time zone | yes |  |  |  |
| 23 | `finished_at` | timestamp with time zone | yes |  |  |  |

**Primary key:** (`id`)

**Indexes**

- `momentum_runs_pkey` (primary): `CREATE UNIQUE INDEX momentum_runs_pkey ON momentum.momentum_runs USING btree (id)`

**Sample rows (up to 5)**

| `id` | `run_date` | `as_of_bar_date` | `adjustment_type` | `momentum_rule` | `threshold_5d` | `threshold_15d` | `threshold_30d` | `status` | `symbols_requested` | `symbols_computed` | `symbols_skipped` | `symbols_failed` | `momentum_flagged` | `signals_submitted` | `signals_accepted` | `signals_duplicate` | `signals_unresolved` | `signals_failed` | `error_message` | `duration_seconds` | `started_at` | `finished_at` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-07-28 | 2026-07-27 | unadjusted | ALL | 0.000000 | 0.000000 | 0.000000 | running | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NULL | NULL | 2026-07-28 15:38:27.006751+09:00 | NULL |
| 2 | 2026-07-28 | 2026-06-09 | unadjusted | ALL | 0.000000 | 0.000000 | 0.000000 | completed | 13221 | 4133 | 9088 | 0 | 819 | 0 | 0 | 0 | 0 | 0 | NULL | 4.523 | 2026-07-28 15:42:51.626718+09:00 | 2026-07-28 15:42:56.132400+09:00 |
| 3 | 2026-07-28 | 2026-06-10 | unadjusted | ALL | 0.000000 | 0.000000 | 0.000000 | completed | 13221 | 4145 | 9076 | 0 | 839 | 0 | 0 | 0 | 0 | 0 | NULL | 8.306 | 2026-07-28 15:42:56.165043+09:00 | 2026-07-28 15:43:04.452944+09:00 |
| 4 | 2026-07-28 | 2026-06-12 | unadjusted | ALL | 0.000000 | 0.000000 | 0.000000 | completed | 13221 | 4154 | 9067 | 0 | 1206 | 0 | 0 | 0 | 0 | 0 | NULL | 8.341 | 2026-07-28 15:43:04.487905+09:00 | 2026-07-28 15:43:12.808286+09:00 |
| 5 | 2026-07-28 | 2026-06-15 | unadjusted | ALL | 0.000000 | 0.000000 | 0.000000 | completed | 13221 | 4154 | 9067 | 0 | 1818 | 0 | 0 | 0 | 0 | 0 | NULL | 8.743 | 2026-07-28 15:43:12.845055+09:00 | 2026-07-28 15:43:21.567151+09:00 |

#### `momentum.signal_submissions` — table

| Property | Value |
|---|---|
| Exact rows | 0 |
| Total size | 32.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('momentum.signal_submissions_id_seq'::regclass) | PK |  |
| 2 | `run_id` | bigint | yes |  |  |  |
| 3 | `symbol_id` | integer | yes |  |  |  |
| 4 | `ticker` | text | no |  |  |  |
| 5 | `bar_date` | date | no |  |  |  |
| 6 | `idempotency_key` | text | no |  |  |  |
| 7 | `source` | text | no |  |  |  |
| 8 | `direction` | text | yes |  |  |  |
| 9 | `score` | numeric(9,6) | yes |  |  |  |
| 10 | `status` | text | no |  |  |  |
| 11 | `signal_cache_id` | text | yes |  |  |  |
| 12 | `http_status` | integer | yes |  |  |  |
| 13 | `error` | text | yes |  |  |  |
| 14 | `submitted_at` | timestamp with time zone | yes | now() |  |  |
| 15 | `submission_count` | integer | no | 1 |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `signal_submissions_run_id_fkey`: (`run_id`) → `momentum.momentum_runs` (`id`)

**Unique constraints**

- `uq_signal_submissions_ticker_bar_date`: (`ticker`, `bar_date`)

**Indexes**

- `signal_submissions_pkey` (primary): `CREATE UNIQUE INDEX signal_submissions_pkey ON momentum.signal_submissions USING btree (id)`
- `ix_signal_submissions_run_id`: `CREATE INDEX ix_signal_submissions_run_id ON momentum.signal_submissions USING btree (run_id)`
- `uq_signal_submissions_ticker_bar_date` (unique): `CREATE UNIQUE INDEX uq_signal_submissions_ticker_bar_date ON momentum.signal_submissions USING btree (ticker, bar_date)`

**Sample rows (up to 5)**

_No rows or not selectable._

## Schema `monitoring`

### Tables

#### `monitoring.alembic_version_cron_runner` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `version_num` | character varying(32) | no |  | PK |  |

**Primary key:** (`version_num`)

**Indexes**

- `alembic_version_cron_runner_pkc` (primary): `CREATE UNIQUE INDEX alembic_version_cron_runner_pkc ON monitoring.alembic_version_cron_runner USING btree (version_num)`

**Sample rows (up to 5)**

| `version_num` |
|---|
| 0002_move_to_monitoring_schema |

#### `monitoring.cron_runner_job_runs` — table

| Property | Value |
|---|---|
| Approx. rows | 55 |
| Exact rows | 71 |
| Total size | 288.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | character varying | no |  | PK |  |
| 2 | `job_name` | character varying | no |  |  |  |
| 3 | `attempt` | integer | no | 1 |  |  |
| 4 | `status` | character varying | no |  |  |  |
| 5 | `exit_code` | integer | yes |  |  |  |
| 6 | `started_at` | timestamp with time zone | no |  |  |  |
| 7 | `finished_at` | timestamp with time zone | yes |  |  |  |
| 8 | `duration_ms` | integer | yes |  |  |  |
| 9 | `stdout` | text | yes |  |  |  |
| 10 | `stderr` | text | yes |  |  |  |
| 11 | `error_message` | text | yes |  |  |  |

**Primary key:** (`id`)

**Indexes**

- `cron_runner_job_runs_pkey` (primary): `CREATE UNIQUE INDEX cron_runner_job_runs_pkey ON monitoring.cron_runner_job_runs USING btree (id)`
- `ix_cron_runner_job_runs_job_name`: `CREATE INDEX ix_cron_runner_job_runs_job_name ON monitoring.cron_runner_job_runs USING btree (job_name)`

**Sample rows (up to 5)**

| `id` | `job_name` | `attempt` | `status` | `exit_code` | `started_at` | `finished_at` | `duration_ms` | `stdout` | `stderr` | `error_message` |
|---|---|---|---|---|---|---|---|---|---|---|
| 6b6a5761-488c-42fd-ac57-7ebc695df140 | daily_trades_report | 1 | success | 0 | 2026-09-02 12:30:36.829569+09:00 | 2026-09-02 12:30:43.318472+09:00 | 6486 | raw_daily_trades={"error": "HTTPError: 404 Client Error: Not Found for url: h... |  | NULL |
| aeb36d01-9c4f-49a1-a78e-c75a56d6f344 | sticky_notes_report | 1 | success | 0 | 2026-09-02 22:30:41.380045+09:00 | 2026-09-02 22:31:04.706002+09:00 | 23198 | raw_sticky_notes=[{"id": 584, "symbol": "XRP", "trigger_reason": "Long Term M... |  | NULL |
| c34c1292-0646-476e-b212-a942376077e1 | daily_ingestion_report | 1 | success | 0 | 2026-09-03 10:30:43.502652+09:00 | 2026-09-03 10:30:57.221079+09:00 | 13714 | raw_latest_runs={"quant_symbols": {"id": 128, "vendor": "massive", "endpoint"... |  | NULL |
| e89e1213-3254-43c1-bbb4-4086e070d75a | streaming_status_report | 1 | failed | 1 | 2026-09-03 12:15:43.807264+09:00 | 2026-09-03 12:17:44.380392+09:00 | 120571 | raw_streaming_status=[{"id": "59ad3752-58b8-4125-8ff3-4be0c9a9fed4", "ticker"... | Traceback (most recent call last):   File "/usr/local/lib/python3.12/site-pac... | NULL |
| 8823d9da-ef00-43d8-83e9-17cfd8fede27 | streaming_status_report | 2 | failed | 1 | 2026-09-03 12:18:44.383739+09:00 | 2026-09-03 12:20:44.913822+09:00 | 120528 | raw_streaming_status=[{"id": "59ad3752-58b8-4125-8ff3-4be0c9a9fed4", "ticker"... | Traceback (most recent call last):   File "/usr/local/lib/python3.12/site-pac... | NULL |

## Schema `positions`

### Sequences

| Name | Type | Start | Min | Max | Increment |
|---|---|--:|--:|--:|--:|
| `portfolios_id_seq` | integer | 1 | 1 | 2147483647 | 1 |
| `position_ledger_entries_id_seq` | integer | 1 | 1 | 2147483647 | 1 |
| `position_lots_id_seq` | integer | 1 | 1 | 2147483647 | 1 |
| `position_snapshots_id_seq` | integer | 1 | 1 | 2147483647 | 1 |
| `positions_id_seq` | integer | 1 | 1 | 2147483647 | 1 |
| `reconciliation_runs_id_seq` | integer | 1 | 1 | 2147483647 | 1 |
| `reconciliation_warnings_id_seq` | integer | 1 | 1 | 2147483647 | 1 |
| `worker_heartbeats_id_seq` | integer | 1 | 1 | 2147483647 | 1 |

### Foreign key relationships

- `positions.position_ledger_entries` (`portfolio_id`) → `positions.portfolios` (`id`)
- `positions.position_ledger_entries` (`position_id`) → `positions.positions` (`id`)
- `positions.position_lots` (`portfolio_id`) → `positions.portfolios` (`id`)
- `positions.position_lots` (`position_id`) → `positions.positions` (`id`)
- `positions.position_snapshots` (`portfolio_id`) → `positions.portfolios` (`id`)
- `positions.position_snapshots` (`position_id`) → `positions.positions` (`id`)
- `positions.positions` (`portfolio_id`) → `positions.portfolios` (`id`)
- `positions.reconciliation_warnings` (`portfolio_id`) → `positions.portfolios` (`id`)
- `positions.reconciliation_warnings` (`position_id`) → `positions.positions` (`id`)
- `positions.reconciliation_warnings` (`run_id`) → `positions.reconciliation_runs` (`id`)

### Tables

#### `positions.portfolios` — table

| Property | Value |
|---|---|
| Exact rows | 2 |
| Total size | 48.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | integer | no | nextval('positions.portfolios_id_seq'::regclass) | PK |  |
| 2 | `name` | text | no |  |  |  |
| 3 | `portfolio_type` | text | no | 'paper'::text |  |  |
| 4 | `currency` | text | no | 'USD'::text |  |  |
| 5 | `enabled` | boolean | no | true |  |  |
| 6 | `metadata` | jsonb | no | '{}'::jsonb |  |  |
| 7 | `created_at` | timestamp with time zone | no | now() |  |  |
| 8 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Unique constraints**

- `portfolios_name_key`: (`name`)

**Indexes**

- `portfolios_pkey` (primary): `CREATE UNIQUE INDEX portfolios_pkey ON positions.portfolios USING btree (id)`
- `portfolios_name_key` (unique): `CREATE UNIQUE INDEX portfolios_name_key ON positions.portfolios USING btree (name)`

**Sample rows (up to 5)**

| `id` | `name` | `portfolio_type` | `currency` | `enabled` | `metadata` | `created_at` | `updated_at` |
|---|---|---|---|---|---|---|---|
| 1 | 4948 | manual | USD | True | {} | 2026-06-11 11:36:30.093676+09:00 | 2026-06-11 11:36:30.093676+09:00 |
| 2 | Fidelity 4948 | manual | USD | True | {} | 2026-06-11 11:36:58.465030+09:00 | 2026-06-11 11:36:58.465030+09:00 |

#### `positions.position_ledger_entries` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 128.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | integer | no | nextval('positions.position_ledger_entries_id_seq'::regclass) | PK |  |
| 2 | `portfolio_id` | integer | no |  |  |  |
| 3 | `position_id` | integer | yes |  |  |  |
| 4 | `symbol_id` | integer | yes |  |  |  |
| 5 | `submitted_ticker` | text | no |  |  |  |
| 6 | `market` | text | no | 'stocks'::text |  |  |
| 7 | `locale` | text | no | 'us'::text |  |  |
| 8 | `idempotency_key` | text | no |  |  |  |
| 9 | `source` | text | no |  |  |  |
| 10 | `source_event_id` | text | yes |  |  |  |
| 11 | `event_type` | text | no |  |  |  |
| 12 | `quantity_delta` | numeric(20,8) | no | 0 |  |  |
| 13 | `price` | numeric(20,8) | yes |  |  |  |
| 14 | `fees` | numeric(20,8) | no | 0 |  |  |
| 15 | `occurred_at` | timestamp with time zone | no |  |  |  |
| 16 | `reason` | text | no |  |  |  |
| 17 | `tags` | jsonb | no | '[]'::jsonb |  |  |
| 18 | `metadata` | jsonb | no | '{}'::jsonb |  |  |
| 19 | `created_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `position_ledger_entries_portfolio_id_fkey`: (`portfolio_id`) → `positions.portfolios` (`id`)
- `position_ledger_entries_position_id_fkey`: (`position_id`) → `positions.positions` (`id`)

**Unique constraints**

- `position_ledger_entries_idempotency_key_key`: (`idempotency_key`)

**Indexes**

- `position_ledger_entries_pkey` (primary): `CREATE UNIQUE INDEX position_ledger_entries_pkey ON positions.position_ledger_entries USING btree (id)`
- `idx_ledger_event_type`: `CREATE INDEX idx_ledger_event_type ON positions.position_ledger_entries USING btree (event_type)`
- `idx_ledger_occurred_at`: `CREATE INDEX idx_ledger_occurred_at ON positions.position_ledger_entries USING btree (occurred_at)`
- `idx_ledger_portfolio`: `CREATE INDEX idx_ledger_portfolio ON positions.position_ledger_entries USING btree (portfolio_id)`
- `idx_ledger_source`: `CREATE INDEX idx_ledger_source ON positions.position_ledger_entries USING btree (source)`
- `idx_ledger_ticker`: `CREATE INDEX idx_ledger_ticker ON positions.position_ledger_entries USING btree (submitted_ticker)`
- `position_ledger_entries_idempotency_key_key` (unique): `CREATE UNIQUE INDEX position_ledger_entries_idempotency_key_key ON positions.position_ledger_entries USING btree (idempotency_key)`

**Sample rows (up to 5)**

| `id` | `portfolio_id` | `position_id` | `symbol_id` | `submitted_ticker` | `market` | `locale` | `idempotency_key` | `source` | `source_event_id` | `event_type` | `quantity_delta` | `price` | `fees` | `occurred_at` | `reason` | `tags` | `metadata` | `created_at` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | NULL | MSFT | stocks | us | 4948:web:MSFT:1781146084087 | web-ui | NULL | opening_balance | 18.00000000 | 450.24000000 | 0E-8 | 2026-06-01 09:00:00+09:00 | Stock grant | [] | {} | 2026-06-11 11:48:04.088370+09:00 |

#### `positions.position_lots` — table

| Property | Value |
|---|---|
| Exact rows | 0 |
| Total size | 32.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | integer | no | nextval('positions.position_lots_id_seq'::regclass) | PK |  |
| 2 | `position_id` | integer | no |  |  |  |
| 3 | `portfolio_id` | integer | no |  |  |  |
| 4 | `symbol_id` | integer | yes |  |  |  |
| 5 | `submitted_ticker` | text | no |  |  |  |
| 6 | `lot_identifier` | text | yes |  |  |  |
| 7 | `quantity` | numeric(20,8) | no | 0 |  |  |
| 8 | `cost_basis` | numeric(20,8) | no | 0 |  |  |
| 9 | `acquired_at` | timestamp with time zone | yes |  |  |  |
| 10 | `closed_at` | timestamp with time zone | yes |  |  |  |
| 11 | `status` | text | no | 'open'::text |  |  |
| 12 | `metadata` | jsonb | no | '{}'::jsonb |  |  |
| 13 | `created_at` | timestamp with time zone | no | now() |  |  |
| 14 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `position_lots_portfolio_id_fkey`: (`portfolio_id`) → `positions.portfolios` (`id`)
- `position_lots_position_id_fkey`: (`position_id`) → `positions.positions` (`id`)

**Unique constraints**

- `position_lots_position_id_lot_identifier_key`: (`position_id`, `lot_identifier`)

**Indexes**

- `position_lots_pkey` (primary): `CREATE UNIQUE INDEX position_lots_pkey ON positions.position_lots USING btree (id)`
- `idx_position_lots_position`: `CREATE INDEX idx_position_lots_position ON positions.position_lots USING btree (position_id)`
- `position_lots_position_id_lot_identifier_key` (unique): `CREATE UNIQUE INDEX position_lots_position_id_lot_identifier_key ON positions.position_lots USING btree (position_id, lot_identifier)`

**Sample rows (up to 5)**

_No rows or not selectable._

#### `positions.position_snapshots` — table

| Property | Value |
|---|---|
| Exact rows | 0 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | integer | no | nextval('positions.position_snapshots_id_seq'::regclass) | PK |  |
| 2 | `position_id` | integer | no |  |  |  |
| 3 | `portfolio_id` | integer | no |  |  |  |
| 4 | `symbol_id` | integer | yes |  |  |  |
| 5 | `submitted_ticker` | text | no |  |  |  |
| 6 | `quantity` | numeric(20,8) | no |  |  |  |
| 7 | `average_cost` | numeric(20,8) | no |  |  |  |
| 8 | `market_value` | numeric(20,8) | no | 0 |  |  |
| 9 | `realized_pnl` | numeric(20,8) | no | 0 |  |  |
| 10 | `snapshot_at` | timestamp with time zone | no | now() |  |  |
| 11 | `created_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `position_snapshots_portfolio_id_fkey`: (`portfolio_id`) → `positions.portfolios` (`id`)
- `position_snapshots_position_id_fkey`: (`position_id`) → `positions.positions` (`id`)

**Indexes**

- `position_snapshots_pkey` (primary): `CREATE UNIQUE INDEX position_snapshots_pkey ON positions.position_snapshots USING btree (id)`
- `idx_snapshots_position`: `CREATE INDEX idx_snapshots_position ON positions.position_snapshots USING btree (position_id)`

**Sample rows (up to 5)**

_No rows or not selectable._

#### `positions.positions` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 96.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | integer | no | nextval('positions.positions_id_seq'::regclass) | PK |  |
| 2 | `portfolio_id` | integer | no |  |  |  |
| 3 | `symbol_id` | integer | yes |  |  |  |
| 4 | `submitted_ticker` | text | no |  |  |  |
| 5 | `market` | text | no | 'stocks'::text |  |  |
| 6 | `locale` | text | no | 'us'::text |  |  |
| 7 | `quantity` | numeric(20,8) | no | 0 |  |  |
| 8 | `average_cost` | numeric(20,8) | no | 0 |  |  |
| 9 | `market_value` | numeric(20,8) | no | 0 |  |  |
| 10 | `realized_pnl` | numeric(20,8) | no | 0 |  |  |
| 11 | `unrealized_pnl` | numeric(20,8) | no | 0 |  |  |
| 12 | `status` | text | no | 'open'::text |  |  |
| 13 | `metadata` | jsonb | no | '{}'::jsonb |  |  |
| 14 | `created_at` | timestamp with time zone | no | now() |  |  |
| 15 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `positions_portfolio_id_fkey`: (`portfolio_id`) → `positions.portfolios` (`id`)

**Unique constraints**

- `positions_portfolio_id_submitted_ticker_market_locale_key`: (`portfolio_id`, `submitted_ticker`, `market`, `locale`)

**Indexes**

- `positions_pkey` (primary): `CREATE UNIQUE INDEX positions_pkey ON positions.positions USING btree (id)`
- `idx_positions_portfolio`: `CREATE INDEX idx_positions_portfolio ON positions.positions USING btree (portfolio_id)`
- `idx_positions_status`: `CREATE INDEX idx_positions_status ON positions.positions USING btree (status)`
- `idx_positions_ticker`: `CREATE INDEX idx_positions_ticker ON positions.positions USING btree (submitted_ticker)`
- `positions_portfolio_id_submitted_ticker_market_locale_key` (unique): `CREATE UNIQUE INDEX positions_portfolio_id_submitted_ticker_market_locale_key ON positions.positions USING btree (portfolio_id, submitted_ticker, market, locale)`

**Sample rows (up to 5)**

| `id` | `portfolio_id` | `symbol_id` | `submitted_ticker` | `market` | `locale` | `quantity` | `average_cost` | `market_value` | `realized_pnl` | `unrealized_pnl` | `status` | `metadata` | `created_at` | `updated_at` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | NULL | MSFT | stocks | us | 18.00000000 | 450.24000000 | 0E-8 | 0E-8 | 0E-8 | open | {} | 2026-06-11 11:48:04.088370+09:00 | 2026-06-11 11:48:04.088370+09:00 |

#### `positions.quant_positions_alembic_version` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `version_num` | character varying(32) | no |  | PK |  |

**Primary key:** (`version_num`)

**Indexes**

- `quant_positions_alembic_version_pkc` (primary): `CREATE UNIQUE INDEX quant_positions_alembic_version_pkc ON positions.quant_positions_alembic_version USING btree (version_num)`

**Sample rows (up to 5)**

| `version_num` |
|---|
| 0002_positions_schema |

#### `positions.reconciliation_runs` — table

| Property | Value |
|---|---|
| Approx. rows | 23,086 |
| Exact rows | 23,310 |
| Total size | 2.7 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | integer | no | nextval('positions.reconciliation_runs_id_seq'::regclass) | PK |  |
| 2 | `status` | text | no | 'running'::text |  |  |
| 3 | `positions_checked` | integer | no | 0 |  |  |
| 4 | `warnings_found` | integer | no | 0 |  |  |
| 5 | `started_at` | timestamp with time zone | no | now() |  |  |
| 6 | `completed_at` | timestamp with time zone | yes |  |  |  |
| 7 | `error_message` | text | yes |  |  |  |
| 8 | `created_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Indexes**

- `reconciliation_runs_pkey` (primary): `CREATE UNIQUE INDEX reconciliation_runs_pkey ON positions.reconciliation_runs USING btree (id)`

**Sample rows (up to 5)**

| `id` | `status` | `positions_checked` | `warnings_found` | `started_at` | `completed_at` | `error_message` | `created_at` |
|---|---|---|---|---|---|---|---|
| 1 | completed | 0 | 0 | 2026-06-10 18:21:51.648237+09:00 | 2026-06-10 18:21:51.648237+09:00 | NULL | 2026-06-10 18:21:51.648237+09:00 |
| 2 | completed | 0 | 0 | 2026-06-10 18:26:51.683439+09:00 | 2026-06-10 18:26:51.683439+09:00 | NULL | 2026-06-10 18:26:51.683439+09:00 |
| 3 | completed | 0 | 0 | 2026-06-10 18:29:07.644098+09:00 | 2026-06-10 18:29:07.644098+09:00 | NULL | 2026-06-10 18:29:07.644098+09:00 |
| 4 | completed | 0 | 0 | 2026-06-10 18:34:07.688390+09:00 | 2026-06-10 18:34:07.688390+09:00 | NULL | 2026-06-10 18:34:07.688390+09:00 |
| 5 | completed | 0 | 0 | 2026-06-10 18:39:07.722820+09:00 | 2026-06-10 18:39:07.722820+09:00 | NULL | 2026-06-10 18:39:07.722820+09:00 |

#### `positions.reconciliation_warnings` — table

| Property | Value |
|---|---|
| Exact rows | 0 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | integer | no | nextval('positions.reconciliation_warnings_id_seq'::regclass) | PK |  |
| 2 | `run_id` | integer | no |  |  |  |
| 3 | `portfolio_id` | integer | no |  |  |  |
| 4 | `position_id` | integer | yes |  |  |  |
| 5 | `symbol_id` | integer | yes |  |  |  |
| 6 | `submitted_ticker` | text | no |  |  |  |
| 7 | `warning_type` | text | no |  |  |  |
| 8 | `expected_quantity` | numeric(20,8) | yes |  |  |  |
| 9 | `actual_quantity` | numeric(20,8) | yes |  |  |  |
| 10 | `detail` | text | yes |  |  |  |
| 11 | `created_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `reconciliation_warnings_portfolio_id_fkey`: (`portfolio_id`) → `positions.portfolios` (`id`)
- `reconciliation_warnings_position_id_fkey`: (`position_id`) → `positions.positions` (`id`)
- `reconciliation_warnings_run_id_fkey`: (`run_id`) → `positions.reconciliation_runs` (`id`)

**Indexes**

- `reconciliation_warnings_pkey` (primary): `CREATE UNIQUE INDEX reconciliation_warnings_pkey ON positions.reconciliation_warnings USING btree (id)`
- `idx_warnings_run`: `CREATE INDEX idx_warnings_run ON positions.reconciliation_warnings USING btree (run_id)`

**Sample rows (up to 5)**

_No rows or not selectable._

#### `positions.worker_heartbeats` — table

| Property | Value |
|---|---|
| Approx. rows | 1 |
| Exact rows | 1 |
| Total size | 80.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | integer | no | nextval('positions.worker_heartbeats_id_seq'::regclass) | PK |  |
| 2 | `worker_name` | text | no |  |  |  |
| 3 | `last_heartbeat` | timestamp with time zone | no | now() |  |  |
| 4 | `status` | text | no | 'alive'::text |  |  |
| 5 | `metadata` | jsonb | no | '{}'::jsonb |  |  |
| 6 | `created_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Unique constraints**

- `worker_heartbeats_worker_name_key`: (`worker_name`)

**Indexes**

- `worker_heartbeats_pkey` (primary): `CREATE UNIQUE INDEX worker_heartbeats_pkey ON positions.worker_heartbeats USING btree (id)`
- `worker_heartbeats_worker_name_key` (unique): `CREATE UNIQUE INDEX worker_heartbeats_worker_name_key ON positions.worker_heartbeats USING btree (worker_name)`

**Sample rows (up to 5)**

| `id` | `worker_name` | `last_heartbeat` | `status` | `metadata` | `created_at` |
|---|---|---|---|---|---|
| 1 | reconciliation-worker | 2026-09-18 10:48:46.060115+09:00 | alive | {} | 2026-06-10 18:21:51.648237+09:00 |

## Schema `public`

## Schema `reddit`

### Sequences

| Name | Type | Start | Min | Max | Increment |
|---|---|--:|--:|--:|--:|
| `cycle_runs_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `distillations_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `emission_log_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `llm_extractions_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `reddit_items_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |

### Foreign key relationships

- `reddit.distillations` (`reddit_fullname`) → `reddit.reddit_items` (`fullname`)
- `reddit.llm_extractions` (`reddit_fullname`) → `reddit.reddit_items` (`fullname`)

### Tables

#### `reddit.alembic_version_reddit` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `version_num` | character varying(32) | no |  | PK |  |

**Primary key:** (`version_num`)

**Indexes**

- `alembic_version_reddit_pkc` (primary): `CREATE UNIQUE INDEX alembic_version_reddit_pkc ON reddit.alembic_version_reddit USING btree (version_num)`

**Sample rows (up to 5)**

| `version_num` |
|---|
| 0005_distill_attempts |

#### `reddit.cycle_runs` — table

| Property | Value |
|---|---|
| Approx. rows | 18,546 |
| Exact rows | 18,186 |
| Total size | 5.3 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('reddit.cycle_runs_id_seq'::regclass) | PK |  |
| 2 | `run_type` | text | no |  |  |  |
| 3 | `started_at` | timestamp with time zone | no |  |  |  |
| 4 | `finished_at` | timestamp with time zone | no |  |  |  |
| 5 | `result` | jsonb | no | '{}'::jsonb |  |  |
| 6 | `error` | text | yes |  |  |  |

**Primary key:** (`id`)

**Indexes**

- `cycle_runs_pkey` (primary): `CREATE UNIQUE INDEX cycle_runs_pkey ON reddit.cycle_runs USING btree (id)`
- `ix_cycle_runs_started`: `CREATE INDEX ix_cycle_runs_started ON reddit.cycle_runs USING btree (started_at DESC)`
- `ix_cycle_runs_type`: `CREATE INDEX ix_cycle_runs_type ON reddit.cycle_runs USING btree (run_type, started_at DESC)`

**Sample rows (up to 5)**

| `id` | `run_type` | `started_at` | `finished_at` | `result` | `error` |
|---|---|---|---|---|---|
| 1 | process | 2026-08-07 16:14:20.777107+09:00 | 2026-08-07 16:14:20.796572+09:00 | {"findings": 0, "items_failed": 0, "items_distilled": 0, "signals_emitted": 0... | NULL |
| 2 | ingest | 2026-08-07 16:14:20.777643+09:00 | 2026-08-07 16:17:40.501941+09:00 | {"errors": 0, "posts_new": 0, "comments_new": 0, "cursor_fullname": null, "po... | NULL |
| 3 | process | 2026-08-07 16:19:20.798404+09:00 | 2026-08-07 16:19:20.805656+09:00 | {"findings": 0, "items_failed": 0, "items_distilled": 0, "signals_emitted": 0... | NULL |
| 4 | process | 2026-08-07 16:24:20.806631+09:00 | 2026-08-07 16:24:20.813038+09:00 | {"findings": 0, "items_failed": 0, "items_distilled": 0, "signals_emitted": 0... | NULL |
| 5 | ingest | 2026-08-07 16:22:40.503644+09:00 | 2026-08-07 16:26:21.994487+09:00 | {"errors": 0, "posts_new": 1, "comments_new": 0, "cursor_fullname": null, "po... | NULL |

#### `reddit.distillations` — table

| Property | Value |
|---|---|
| Approx. rows | 1,777 |
| Exact rows | 1,952 |
| Total size | 10.7 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('reddit.distillations_id_seq'::regclass) | PK |  |
| 2 | `reddit_fullname` | text | no |  |  |  |
| 3 | `request_id` | text | no |  |  |  |
| 4 | `request` | jsonb | no |  |  |  |
| 5 | `response` | jsonb | no |  |  |  |
| 6 | `created_at` | timestamp with time zone | no | now() |  |  |
| 7 | `schema_version` | integer | no | 1 |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `distillations_reddit_fullname_fkey`: (`reddit_fullname`) → `reddit.reddit_items` (`fullname`)

**Unique constraints**

- `distillations_reddit_fullname_key`: (`reddit_fullname`)

**Indexes**

- `distillations_pkey` (primary): `CREATE UNIQUE INDEX distillations_pkey ON reddit.distillations USING btree (id)`
- `distillations_reddit_fullname_key` (unique): `CREATE UNIQUE INDEX distillations_reddit_fullname_key ON reddit.distillations USING btree (reddit_fullname)`
- `ix_reddit_distillations_created`: `CREATE INDEX ix_reddit_distillations_created ON reddit.distillations USING btree (created_at DESC)`
- `ix_reddit_distillations_request_id`: `CREATE INDEX ix_reddit_distillations_request_id ON reddit.distillations USING btree (request_id)`

**Sample rows (up to 5)**

| `id` | `reddit_fullname` | `request_id` | `request` | `response` | `created_at` | `schema_version` |
|---|---|---|---|---|---|---|
| 1 | t3_1vnwbfw | 5d1cabc5-e17b-40ef-8f7e-c35f56d5e865 | {"text": "MSN-- Jeff Bezos files to sell $4.07B in Amazon stock as consortium... | {"source": {"source": "quant_reddit", "observed_at": "2026-08-14T03:42:11.847... | 2026-08-17 23:53:26.792917+09:00 | 1 |
| 2 | t3_1vnwhhi | 82b69109-088e-4159-b736-6a5516d54574 | {"text": "Ticker: SE UN (ADR) later but we got to talk about Tencent first to... | {"source": {"source": "quant_reddit", "observed_at": "2026-08-14T03:50:42.254... | 2026-08-17 23:53:26.801091+09:00 | 1 |
| 3 | t3_1vo2iin | d02d45e3-7d4f-466f-a000-7bb434f014f6 | {"text": "This is the daily discussion, so anything stocks related is fine, b... | {"source": {"source": "quant_reddit", "observed_at": "2026-08-14T09:30:11.160... | 2026-08-17 23:53:26.824063+09:00 | 1 |
| 4 | t3_1vo5a4p | 133cecad-f0c7-49bb-b66c-834de0a9236a | {"text": "Here are today's top pre-market performers showing the biggest move... | {"source": {"source": "quant_reddit", "observed_at": "2026-08-14T12:00:13.123... | 2026-08-17 23:53:26.835608+09:00 | 1 |
| 5 | t3_1vo77bp | 8443088b-bf7f-4732-ab48-7093888f3dc5 | {"text": "https://www.whitehouse.gov/fact-sheets/2026/08/fact-sheet-president... | {"source": {"source": "quant_reddit", "observed_at": "2026-08-14T13:23:55.266... | 2026-08-17 23:53:26.842367+09:00 | 1 |

#### `reddit.emission_log` — table

| Property | Value |
|---|---|
| Approx. rows | 0 |
| Exact rows | 0 |
| Total size | 104.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('reddit.emission_log_id_seq'::regclass) | PK |  |
| 2 | `target` | text | no |  |  |  |
| 3 | `idempotency_key` | text | no |  |  |  |
| 4 | `ticker` | text | yes |  |  |  |
| 5 | `request` | jsonb | no | '{}'::jsonb |  |  |
| 6 | `status` | text | no |  |  |  |
| 7 | `http_status` | integer | yes |  |  |  |
| 8 | `response_id` | text | yes |  |  |  |
| 9 | `attempts` | integer | no | 1 |  |  |
| 10 | `created_at` | timestamp with time zone | no | now() |  |  |
| 11 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Unique constraints**

- `uq_reddit_emission`: (`target`, `idempotency_key`)

**Indexes**

- `emission_log_pkey` (primary): `CREATE UNIQUE INDEX emission_log_pkey ON reddit.emission_log USING btree (id)`
- `ix_reddit_emission_created`: `CREATE INDEX ix_reddit_emission_created ON reddit.emission_log USING btree (created_at DESC)`
- `ix_reddit_emission_target`: `CREATE INDEX ix_reddit_emission_target ON reddit.emission_log USING btree (target, status)`
- `ix_reddit_emission_ticker`: `CREATE INDEX ix_reddit_emission_ticker ON reddit.emission_log USING btree (ticker)`
- `uq_reddit_emission` (unique): `CREATE UNIQUE INDEX uq_reddit_emission ON reddit.emission_log USING btree (target, idempotency_key)`

**Sample rows (up to 5)**

_No rows or not selectable._

#### `reddit.ingest_cursor` — table

| Property | Value |
|---|---|
| Approx. rows | 18 |
| Exact rows | 18 |
| Total size | 64.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `source_key` | text | no |  | PK |  |
| 2 | `last_fullname` | text | yes |  |  |  |
| 3 | `last_created_utc` | timestamp with time zone | yes |  |  |  |
| 4 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`source_key`)

**Indexes**

- `ingest_cursor_pkey` (primary): `CREATE UNIQUE INDEX ingest_cursor_pkey ON reddit.ingest_cursor USING btree (source_key)`

**Sample rows (up to 5)**

| `source_key` | `last_fullname` | `last_created_utc` | `updated_at` |
|---|---|---|---|
| smallstreetbets:new | t3_1wj8jvr | 2026-09-18 07:34:28.541000+09:00 | 2026-09-18 10:01:58.329534+09:00 |
| Stocks_Picks:new | t3_1wjaw5o | 2026-09-18 09:14:57.027000+09:00 | 2026-09-18 10:02:25.857380+09:00 |
| CriticalMineralStocks:new | t3_1wiqu8c | 2026-09-17 20:00:59.826000+09:00 | 2026-09-17 21:12:01.573868+09:00 |
| biotech:new | t3_1wirklw | 2026-09-17 20:38:56.858000+09:00 | 2026-09-17 21:12:43.039459+09:00 |
| UraniumSqueeze:new | t3_1wi7b4a | 2026-09-17 04:32:20.029000+09:00 | 2026-09-18 10:03:32.075761+09:00 |

#### `reddit.llm_extractions` — table

| Property | Value |
|---|---|
| Approx. rows | 0 |
| Exact rows | 0 |
| Total size | 160.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('reddit.llm_extractions_id_seq'::regclass) | PK |  |
| 2 | `reddit_fullname` | text | no |  |  |  |
| 3 | `model` | text | no |  |  |  |
| 4 | `prompt_version` | text | no |  |  |  |
| 5 | `raw_response` | jsonb | no | '{}'::jsonb |  |  |
| 6 | `extracted` | jsonb | no | '[]'::jsonb |  |  |
| 7 | `created_at` | timestamp with time zone | no | now() |  |  |
| 8 | `schema_version` | integer | no | 1 |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `llm_extractions_reddit_fullname_fkey`: (`reddit_fullname`) → `reddit.reddit_items` (`fullname`)

**Unique constraints**

- `uq_reddit_extraction`: (`reddit_fullname`, `model`, `prompt_version`)

**Indexes**

- `llm_extractions_pkey` (primary): `CREATE UNIQUE INDEX llm_extractions_pkey ON reddit.llm_extractions USING btree (id)`
- `ix_reddit_extractions_created`: `CREATE INDEX ix_reddit_extractions_created ON reddit.llm_extractions USING btree (created_at DESC)`
- `uq_reddit_extraction` (unique): `CREATE UNIQUE INDEX uq_reddit_extraction ON reddit.llm_extractions USING btree (reddit_fullname, model, prompt_version)`

**Sample rows (up to 5)**

_No rows or not selectable._

#### `reddit.reddit_items` — table

| Property | Value |
|---|---|
| Approx. rows | 1,901 |
| Exact rows | 1,952 |
| Total size | 8.8 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('reddit.reddit_items_id_seq'::regclass) | PK |  |
| 2 | `fullname` | text | no |  |  |  |
| 3 | `kind` | text | no |  |  |  |
| 4 | `subreddit` | text | no |  |  |  |
| 5 | `author` | text | yes |  |  |  |
| 6 | `title` | text | yes |  |  |  |
| 7 | `body` | text | no | ''::text |  |  |
| 8 | `score` | integer | no | 0 |  |  |
| 9 | `permalink` | text | yes |  |  |  |
| 10 | `parent_fullname` | text | yes |  |  |  |
| 11 | `created_utc` | timestamp with time zone | no |  |  |  |
| 12 | `fetched_at` | timestamp with time zone | no | now() |  |  |
| 13 | `process_state` | text | no | 'new'::text |  |  |
| 14 | `schema_version` | integer | no | 1 |  |  |
| 15 | `job_id` | text | yes |  |  |  |
| 16 | `distill_request` | jsonb | yes |  |  |  |
| 17 | `distill_attempts` | integer | no | 0 |  |  |

**Primary key:** (`id`)

**Unique constraints**

- `reddit_items_fullname_key`: (`fullname`)

**Indexes**

- `reddit_items_pkey` (primary): `CREATE UNIQUE INDEX reddit_items_pkey ON reddit.reddit_items USING btree (id)`
- `ix_reddit_items_fetched`: `CREATE INDEX ix_reddit_items_fetched ON reddit.reddit_items USING btree (fetched_at DESC)`
- `ix_reddit_items_job_id`: `CREATE INDEX ix_reddit_items_job_id ON reddit.reddit_items USING btree (job_id)`
- `ix_reddit_items_state`: `CREATE INDEX ix_reddit_items_state ON reddit.reddit_items USING btree (process_state)`
- `ix_reddit_items_subreddit`: `CREATE INDEX ix_reddit_items_subreddit ON reddit.reddit_items USING btree (subreddit, created_utc DESC)`
- `reddit_items_fullname_key` (unique): `CREATE UNIQUE INDEX reddit_items_fullname_key ON reddit.reddit_items USING btree (fullname)`

**Sample rows (up to 5)**

| `id` | `fullname` | `kind` | `subreddit` | `author` | `title` | `body` | `score` | `permalink` | `parent_fullname` | `created_utc` | `fetched_at` | `process_state` | `schema_version` | `job_id` | `distill_request` | `distill_attempts` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 493 | t3_1vrj99r | post | options | Sauron8 | Help me to understand stop loss | Hello,   Sorry if this sounds newbie, I M still learning with lunch money and... | 13 | https://www.reddit.com/r/options/comments/1vrj99r/help_me_to_understand_stop_... | NULL | 2026-08-18 17:28:58.953000+09:00 | 2026-08-19 06:22:36.453559+09:00 | distilled | 1 | 4d1dbadd-61cd-4cd5-9638-81f7bc930c13 | {"text": "Hello, \n\nSorry if this sounds newbie, I M still learning with lun... | 0 |
| 360 | t3_1vqt123 | post | stocks | eaglessoar | Cerebras Systems (CBRS) Gains on OpenAI Partnership; Valuation Reflects High ... | The recent news centers on Cerebras Systems’ expanding partnership with OpenA... | 1 | https://www.reddit.com/r/stocks/comments/1vqt123/cerebras_systems_cbrs_gains_... | NULL | 2026-08-17 22:55:09.576000+09:00 | 2026-08-17 22:55:16.860467+09:00 | distilled | 1 | 4414a0b2-36a0-47b7-b04e-9adad8fcd4e0 | {"text": "The recent news centers on Cerebras Systems’ expanding partnership ... | 0 |
| 1065 | t3_1w0lqiz | post | stocks | Wealth_data_dude | Mag 7 already did their 100x (and more). So where does the next trillion-doll... | Everyone keeps saying "just buy VOO, VT and chill." Fine. But Goldman's own 1... | 36 | https://www.reddit.com/r/stocks/comments/1w0lqiz/mag_7_already_did_their_100x... | NULL | 2026-08-28 18:28:49.526000+09:00 | 2026-08-28 19:19:36.003249+09:00 | distilled | 1 | 7b15f77b-ca43-438c-a0be-5666d8527ba8 | {"text": "Everyone keeps saying \"just buy VOO, VT and chill.\" Fine. But Gol... | 0 |
| 291 | t1_1 | comment | wallstreetbets | NULL | NULL | airbnb • Promoted Airbnbで得られる収入を見てみよう。きっと思うより多いはず。 Sign Up airbnb.jp u/IdleOn... | 0 | https://www.reddit.com/comments/1vqml37/ | t3_1vqml37 | 2026-08-17 21:53:25.865648+09:00 | 2026-08-17 21:53:25.865648+09:00 | distilled | 1 | f94c6006-0ec9-44ef-8e1c-be5049e970b2 | {"text": "airbnb • Promoted Airbnbで得られる収入を見てみよう。きっと思うより多いはず。 Sign Up airbnb.j... | 0 |
| 293 | t1_3 | comment | wallstreetbets | NULL | NULL | bierbottle • 4h ago SML.load(["BCn0IXEVVv","Bcw8ss0sjY","BTRxosGiQc","Btt5A9m... | 0 | https://www.reddit.com/comments/1vqml37/ | t3_1vqml37 | 2026-08-17 21:53:25.865648+09:00 | 2026-08-17 21:53:25.865648+09:00 | distilled | 1 | 37699e79-2420-4470-a109-0b6c04371385 | {"text": "bierbottle • 4h ago SML.load([\"BCn0IXEVVv\",\"Bcw8ss0sjY\",\"BTRxo... | 0 |

## Schema `sentiment`

### Sequences

| Name | Type | Start | Min | Max | Increment |
|---|---|--:|--:|--:|--:|
| `sentiment_observations_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |

### Tables

#### `sentiment.alembic_version_sentiment` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `version_num` | character varying(32) | no |  | PK |  |

**Primary key:** (`version_num`)

**Indexes**

- `alembic_version_sentiment_pkc` (primary): `CREATE UNIQUE INDEX alembic_version_sentiment_pkc ON sentiment.alembic_version_sentiment USING btree (version_num)`

**Sample rows (up to 5)**

| `version_num` |
|---|
| 0001_sentiment |

#### `sentiment.sentiment_observations` — table

| Property | Value |
|---|---|
| Approx. rows | 15,204 |
| Exact rows | 16,114 |
| Total size | 18.8 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('sentiment.sentiment_observations_id_seq'::regclass) | PK |  |
| 2 | `sentiment_id` | uuid | no |  |  |  |
| 3 | `source` | text | no |  |  |  |
| 4 | `idempotency_key` | text | no |  |  |  |
| 5 | `subject_type` | text | no | 'ticker'::text |  |  |
| 6 | `subject` | text | no |  |  |  |
| 7 | `canonical_subject` | text | no |  |  |  |
| 8 | `sentiment_label` | text | no |  |  |  |
| 9 | `sentiment_score` | double precision | no |  |  |  |
| 10 | `confidence` | double precision | yes |  |  |  |
| 11 | `source_weight` | double precision | yes |  |  |  |
| 12 | `horizon` | text | yes |  |  |  |
| 13 | `market` | text | no | 'stocks'::text |  |  |
| 14 | `locale` | text | no | 'us'::text |  |  |
| 15 | `reason` | text | no | ''::text |  |  |
| 16 | `tags` | jsonb | no | '[]'::jsonb |  |  |
| 17 | `metadata` | jsonb | no | '{}'::jsonb |  |  |
| 18 | `observed_at` | timestamp with time zone | no |  |  |  |
| 19 | `received_at` | timestamp with time zone | no | now() |  |  |
| 20 | `schema_version` | integer | no | 1 |  |  |

**Primary key:** (`id`)

**Unique constraints**

- `sentiment_observations_sentiment_id_key`: (`sentiment_id`)
- `uq_sentiment_source_idem`: (`source`, `idempotency_key`)

**Indexes**

- `sentiment_observations_pkey` (primary): `CREATE UNIQUE INDEX sentiment_observations_pkey ON sentiment.sentiment_observations USING btree (id)`
- `ix_sentiment_label`: `CREATE INDEX ix_sentiment_label ON sentiment.sentiment_observations USING btree (sentiment_label)`
- `ix_sentiment_received`: `CREATE INDEX ix_sentiment_received ON sentiment.sentiment_observations USING btree (received_at DESC)`
- `ix_sentiment_source`: `CREATE INDEX ix_sentiment_source ON sentiment.sentiment_observations USING btree (source)`
- `ix_sentiment_subject`: `CREATE INDEX ix_sentiment_subject ON sentiment.sentiment_observations USING btree (subject_type, canonical_subject, observed_at DESC)`
- `sentiment_observations_sentiment_id_key` (unique): `CREATE UNIQUE INDEX sentiment_observations_sentiment_id_key ON sentiment.sentiment_observations USING btree (sentiment_id)`
- `uq_sentiment_source_idem` (unique): `CREATE UNIQUE INDEX uq_sentiment_source_idem ON sentiment.sentiment_observations USING btree (source, idempotency_key)`

**Sample rows (up to 5)**

| `id` | `sentiment_id` | `source` | `idempotency_key` | `subject_type` | `subject` | `canonical_subject` | `sentiment_label` | `sentiment_score` | `confidence` | `source_weight` | `horizon` | `market` | `locale` | `reason` | `tags` | `metadata` | `observed_at` | `received_at` | `schema_version` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | b7a36d13-45e4-405f-9a2a-c61ae57592c6 | cnbc | cnbc:CNBC_20260702_130000_Squawk_on_the_Street:manufacturing:phi4:v1 | sector | manufacturing | manufacturing | neutral | 0.7 | 0.8 | NULL | 30d | stocks | us | U.S. economy strength driven by manufacturing | ["cnbc", "Squawk_on_the_Street"] | {"show": "Squawk_on_the_Street", "air_date": "2026-07-02", "archive_identifie... | 2026-07-02 22:00:00+09:00 | 2026-07-09 11:45:41.780636+09:00 | 1 |
| 2 | cacf6a07-caef-479c-9258-241e10c8dd94 | cnbc | cnbc:CNBC_20260702_130000_Squawk_on_the_Street:construction:phi4:v1 | sector | construction | construction | neutral | 0.6 | 0.75 | NULL | 30d | stocks | us | U.S. economy strength driven by construction | ["cnbc", "Squawk_on_the_Street"] | {"show": "Squawk_on_the_Street", "air_date": "2026-07-02", "archive_identifie... | 2026-07-02 22:00:00+09:00 | 2026-07-09 11:45:41.798269+09:00 | 1 |
| 3 | dba955e6-9738-480d-ac2d-e8e23a46a043 | cnbc | cnbc:CNBC_20260702_130000_Squawk_on_the_Street:technology:phi4:v1 | sector | technology | technology | neutral | 0.2 | 0.7 | NULL | 30d | stocks | us | Robinhood's move towards hyperscaler brokerage and market volatility in South... | ["cnbc", "Squawk_on_the_Street"] | {"show": "Squawk_on_the_Street", "air_date": "2026-07-02", "archive_identifie... | 2026-07-02 22:00:00+09:00 | 2026-07-09 11:45:41.804645+09:00 | 1 |
| 4 | 3ed33bd4-8dcf-4e04-a317-5d75b34e4c6e | cnbc | cnbc:CNBC_20260702_130000_Squawk_on_the_Street:AAPL:phi4:v1 | ticker | AAPL | AAPL | neutral | 0.1 | 0.6 | NULL | 30d | stocks | us | Tech positioning is tactical, not fundamental | ["cnbc", "Squawk_on_the_Street"] | {"show": "Squawk_on_the_Street", "air_date": "2026-07-02", "archive_identifie... | 2026-07-02 22:00:00+09:00 | 2026-07-09 11:45:41.808303+09:00 | 1 |
| 5 | 54399894-20e9-42cd-b9dd-01e491a7a88a | cnbc | cnbc:CNBC_20260702_130000_Squawk_on_the_Street:BA:phi4:v1 | ticker | BA | BA | neutral | 0.1 | 0.6 | NULL | 30d | stocks | us | Boeing's stock performance discussed with broader economic trends | ["cnbc", "Squawk_on_the_Street"] | {"show": "Squawk_on_the_Street", "air_date": "2026-07-02", "archive_identifie... | 2026-07-02 22:00:00+09:00 | 2026-07-09 11:45:41.812042+09:00 | 1 |

### Functions & procedures

- `reject_mutation()` → trigger _[function, plpgsql]_

## Schema `signals`

### Sequences

| Name | Type | Start | Min | Max | Increment |
|---|---|--:|--:|--:|--:|
| `signal_archive_id_seq` | integer | 1 | 1 | 2147483647 | 1 |

### Tables

#### `signals.alembic_version` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `version_num` | character varying(32) | no |  | PK |  |

**Primary key:** (`version_num`)

**Indexes**

- `alembic_version_pkc` (primary): `CREATE UNIQUE INDEX alembic_version_pkc ON signals.alembic_version USING btree (version_num)`

**Sample rows (up to 5)**

| `version_num` |
|---|
| 0001_signals_schema |

#### `signals.signal_archive` — table

| Property | Value |
|---|---|
| Approx. rows | 11,455 |
| Exact rows | 11,895 |
| Total size | 14.1 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | integer | no | nextval('signals.signal_archive_id_seq'::regclass) | PK |  |
| 2 | `signal_cache_id` | text | no |  |  |  |
| 3 | `source` | text | no |  |  |  |
| 4 | `idempotency_key` | text | no |  |  |  |
| 5 | `submitted_ticker` | text | no |  |  |  |
| 6 | `canonical_ticker` | text | yes |  |  |  |
| 7 | `symbol_id` | integer | yes |  |  |  |
| 8 | `market` | text | no | 'stocks'::text |  |  |
| 9 | `locale` | text | no | 'us'::text |  |  |
| 10 | `signal_type` | text | no | 'watchlist_candidate'::text |  |  |
| 11 | `direction` | text | yes |  |  |  |
| 12 | `score` | double precision | yes |  |  |  |
| 13 | `confidence` | double precision | yes |  |  |  |
| 14 | `horizon` | text | yes |  |  |  |
| 15 | `reason` | text | no | ''::text |  |  |
| 16 | `tags` | jsonb | no | '[]'::jsonb |  |  |
| 17 | `metadata` | jsonb | no | '{}'::jsonb |  |  |
| 18 | `status` | text | no | 'accepted'::text |  |  |
| 19 | `rejection_reason` | text | yes |  |  |  |
| 20 | `received_at` | timestamp with time zone | no | now() |  |  |
| 21 | `processed_at` | timestamp with time zone | yes |  |  |  |
| 22 | `watchlist_entry_id` | text | yes |  |  |  |
| 23 | `schema_version` | integer | no | 1 |  |  |
| 24 | `created_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Unique constraints**

- `signal_archive_source_idempotency_key_key`: (`source`, `idempotency_key`)

**Indexes**

- `signal_archive_pkey` (primary): `CREATE UNIQUE INDEX signal_archive_pkey ON signals.signal_archive USING btree (id)`
- `idx_signal_archive_received_at`: `CREATE INDEX idx_signal_archive_received_at ON signals.signal_archive USING btree (received_at)`
- `idx_signal_archive_signal_type`: `CREATE INDEX idx_signal_archive_signal_type ON signals.signal_archive USING btree (signal_type)`
- `idx_signal_archive_source`: `CREATE INDEX idx_signal_archive_source ON signals.signal_archive USING btree (source)`
- `idx_signal_archive_status`: `CREATE INDEX idx_signal_archive_status ON signals.signal_archive USING btree (status)`
- `idx_signal_archive_ticker`: `CREATE INDEX idx_signal_archive_ticker ON signals.signal_archive USING btree (submitted_ticker)`
- `signal_archive_source_idempotency_key_key` (unique): `CREATE UNIQUE INDEX signal_archive_source_idempotency_key_key ON signals.signal_archive USING btree (source, idempotency_key)`

**Sample rows (up to 5)**

| `id` | `signal_cache_id` | `source` | `idempotency_key` | `submitted_ticker` | `canonical_ticker` | `symbol_id` | `market` | `locale` | `signal_type` | `direction` | `score` | `confidence` | `horizon` | `reason` | `tags` | `metadata` | `status` | `rejection_reason` | `received_at` | `processed_at` | `watchlist_entry_id` | `schema_version` | `created_at` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | signal:cnbc:cnbc:CNBC_20260706_080000_Squawk_Box_Europe:000660.KS:phi4:v1 | cnbc | cnbc:CNBC_20260706_080000_Squawk_Box_Europe:000660.KS:phi4:v1 | 000660.KS | NULL | NULL | stocks | us | cnbc_mention | NULL | NULL | 0.9 | NULL | Set to launch a $28 billion listing on Nasdaq. | ["cnbc", "Squawk_Box_Europe"] | {"show": "Squawk_Box_Europe", "guest": null, "air_date": "2026-07-06", "raw_m... | unresolved | Ticker could not be resolved to a known symbol | 2026-07-10 18:29:39.230657+09:00 | 2026-07-10 18:29:39.230657+09:00 | watchlist:cnbc:cnbc_mention:000660.KS | 1 | 2026-07-10 18:29:39.355914+09:00 |
| 2 | signal:cnbc:cnbc:CNBC_20260706_080000_Squawk_Box_Europe:RJF:phi4:v1 | cnbc | cnbc:CNBC_20260706_080000_Squawk_Box_Europe:RJF:phi4:v1 | RJF | NULL | NULL | stocks | us | cnbc_mention | NULL | NULL | 0.85 | NULL | Discusses strong investor appetite and potential market chop. | ["cnbc", "Squawk_Box_Europe"] | {"show": "Squawk_Box_Europe", "guest": "Matt Horton", "air_date": "2026-07-06... | unresolved | Ticker could not be resolved to a known symbol | 2026-07-10 18:29:39.362360+09:00 | 2026-07-10 18:29:39.362360+09:00 | watchlist:cnbc:cnbc_mention:RJF | 1 | 2026-07-10 18:29:39.370660+09:00 |
| 3 | signal:cnbc:cnbc:CNBC_20260706_080000_Squawk_Box_Europe:BAC:phi4:v1 | cnbc | cnbc:CNBC_20260706_080000_Squawk_Box_Europe:BAC:phi4:v1 | BAC | NULL | NULL | stocks | us | cnbc_mention | NULL | NULL | 0.95 | NULL | Predicts three rate hikes this year. | ["cnbc", "Squawk_Box_Europe"] | {"show": "Squawk_Box_Europe", "guest": null, "air_date": "2026-07-06", "raw_m... | unresolved | Ticker could not be resolved to a known symbol | 2026-07-10 18:29:39.375027+09:00 | 2026-07-10 18:29:39.375027+09:00 | watchlist:cnbc:cnbc_mention:BAC | 1 | 2026-07-10 18:29:39.381754+09:00 |
| 4 | signal:cnbc:cnbc:CNBC_20260706_080000_Squawk_Box_Europe:005930.KS:phi4:v1 | cnbc | cnbc:CNBC_20260706_080000_Squawk_Box_Europe:005930.KS:phi4:v1 | 005930.KS | NULL | NULL | stocks | us | cnbc_mention | NULL | NULL | 0.95 | NULL | Expected to announce an 18-fold increase in Q2 operating profit. | ["cnbc", "Squawk_Box_Europe"] | {"show": "Squawk_Box_Europe", "guest": null, "air_date": "2026-07-06", "raw_m... | unresolved | Ticker could not be resolved to a known symbol | 2026-07-10 18:29:39.388144+09:00 | 2026-07-10 18:29:39.388144+09:00 | watchlist:cnbc:cnbc_mention:005930.KS | 1 | 2026-07-10 18:29:39.394624+09:00 |
| 5 | signal:cnbc:cnbc:CNBC_20260706_080000_Squawk_Box_Europe:2330.TW:phi4:v1 | cnbc | cnbc:CNBC_20260706_080000_Squawk_Box_Europe:2330.TW:phi4:v1 | 2330.TW | NULL | NULL | stocks | us | cnbc_mention | NULL | NULL | 0.9 | NULL | Market concentration risks around Asian AI names. | ["cnbc", "Squawk_Box_Europe"] | {"show": "Squawk_Box_Europe", "guest": null, "air_date": "2026-07-06", "raw_m... | unresolved | Ticker could not be resolved to a known symbol | 2026-07-10 18:29:39.397841+09:00 | 2026-07-10 18:29:39.397841+09:00 | watchlist:cnbc:cnbc_mention:2330.TW | 1 | 2026-07-10 18:29:39.404278+09:00 |

## Schema `stickynotes`

### Sequences

| Name | Type | Start | Min | Max | Increment |
|---|---|--:|--:|--:|--:|
| `query_executions_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `sticky_notes_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |

### Tables

#### `stickynotes.quant_stickynote_alembic_version` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `version_num` | character varying(32) | no |  | PK |  |

**Primary key:** (`version_num`)

**Indexes**

- `quant_stickynote_alembic_version_pkc` (primary): `CREATE UNIQUE INDEX quant_stickynote_alembic_version_pkc ON stickynotes.quant_stickynote_alembic_version USING btree (version_num)`

**Sample rows (up to 5)**

| `version_num` |
|---|
| 005_move_to_stickynotes_schema |

#### `stickynotes.query_executions` — table

| Property | Value |
|---|---|
| Exact rows | 27 |
| Total size | 48.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('stickynotes.query_executions_id_seq'::regclass) | PK |  |
| 2 | `query_id` | character varying(50) | no |  |  |  |
| 3 | `executed_at` | timestamp with time zone | no |  |  |  |
| 4 | `row_count` | integer | yes |  |  |  |
| 5 | `signals_extracted` | integer | yes |  |  |  |
| 6 | `duration_ms` | integer | yes |  |  |  |
| 7 | `status` | character varying(20) | no |  |  |  |
| 8 | `error_message` | text | yes |  |  |  |
| 9 | `created_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Check constraints**

- `ck_execution_status`: CHECK (((status)::text = ANY ((ARRAY['success'::character varying, 'error'::character varying, 'skipped'::character varying])::text[])))

**Indexes**

- `query_executions_pkey` (primary): `CREATE UNIQUE INDEX query_executions_pkey ON stickynotes.query_executions USING btree (id)`
- `idx_query_executions_query_id`: `CREATE INDEX idx_query_executions_query_id ON stickynotes.query_executions USING btree (query_id, executed_at)`

**Sample rows (up to 5)**

| `id` | `query_id` | `executed_at` | `row_count` | `signals_extracted` | `duration_ms` | `status` | `error_message` | `created_at` |
|---|---|---|---|---|---|---|---|---|
| 1 | long_term_momentum_short_term_pullback | 2026-08-21 17:55:20.346940+09:00 | 0 | 144 | 0 | success | NULL | 2026-08-21 17:55:20.347400+09:00 |
| 2 | long_term_momentum_short_term_pullback | 2026-08-22 05:03:58.318530+09:00 | 0 | 0 | 16 | success | NULL | 2026-08-22 05:03:58.328560+09:00 |
| 3 | long_term_momentum_short_term_pullback | 2026-08-23 05:03:58.505792+09:00 | 0 | 80 | 82 | success | NULL | 2026-08-23 05:03:58.506004+09:00 |
| 4 | long_term_momentum_short_term_pullback | 2026-08-24 05:03:58.557196+09:00 | 0 | 0 | 20 | success | NULL | 2026-08-24 05:03:58.562860+09:00 |
| 5 | long_term_momentum_short_term_pullback | 2026-08-25 05:03:58.614996+09:00 | 0 | 0 | 10 | success | NULL | 2026-08-25 05:03:58.620680+09:00 |

#### `stickynotes.sticky_notes` — table

| Property | Value |
|---|---|
| Approx. rows | 165 |
| Exact rows | 165 |
| Total size | 160.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('stickynotes.sticky_notes_id_seq'::regclass) | PK |  |
| 2 | `symbol` | character varying(10) | no |  |  |  |
| 3 | `trigger_reason` | character varying(255) | no |  |  |  |
| 4 | `buy_price` | numeric(10,4) | no |  |  |  |
| 5 | `created_at` | timestamp with time zone | no | now() |  |  |
| 6 | `source_query_id` | character varying(50) | no |  |  |  |
| 7 | `status` | character varying(20) | no | 'active'::character varying |  |  |
| 8 | `notes` | text | yes |  |  |  |
| 9 | `updated_at` | timestamp with time zone | no | now() |  |  |
| 10 | `position_type` | character varying(10) | no | 'LONG'::character varying |  |  |
| 11 | `signal_date` | date | no | CURRENT_DATE |  |  |
| 12 | `sell_price` | numeric(10,4) | yes |  |  |  |

**Primary key:** (`id`)

**Check constraints**

- `ck_position_type`: CHECK (((position_type)::text = ANY ((ARRAY['LONG'::character varying, 'SHORT'::character varying])::text[])))
- `ck_status`: CHECK (((status)::text = ANY ((ARRAY['active'::character varying, 'reviewed'::character varying, 'cancelled'::character varying, 'executed'::character varying])::text[])))

**Indexes**

- `sticky_notes_pkey` (primary): `CREATE UNIQUE INDEX sticky_notes_pkey ON stickynotes.sticky_notes USING btree (id)`
- `idx_sticky_notes_created_at`: `CREATE INDEX idx_sticky_notes_created_at ON stickynotes.sticky_notes USING btree (created_at)`
- `idx_sticky_notes_position_type`: `CREATE INDEX idx_sticky_notes_position_type ON stickynotes.sticky_notes USING btree (position_type)`
- `idx_sticky_notes_signal_date`: `CREATE INDEX idx_sticky_notes_signal_date ON stickynotes.sticky_notes USING btree (signal_date)`
- `idx_sticky_notes_status`: `CREATE INDEX idx_sticky_notes_status ON stickynotes.sticky_notes USING btree (status)`
- `idx_sticky_notes_symbol`: `CREATE INDEX idx_sticky_notes_symbol ON stickynotes.sticky_notes USING btree (symbol)`

**Sample rows (up to 5)**

| `id` | `symbol` | `trigger_reason` | `buy_price` | `created_at` | `source_query_id` | `status` | `notes` | `updated_at` | `position_type` | `signal_date` | `sell_price` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 523 | AU | Long Term Momentum Short Term Pullback | 86.6228 | 2026-09-02 17:09:36.374709+09:00 | long_term_momentum_short_term_pullback | active | NULL | 2026-09-02 17:09:36.374715+09:00 | LONG | 2026-09-02 | 87.4890 |
| 524 | BHP | Long Term Momentum Short Term Pullback | 85.6084 | 2026-09-02 17:09:36.379082+09:00 | long_term_momentum_short_term_pullback | active | NULL | 2026-09-02 17:09:36.379084+09:00 | LONG | 2026-09-02 | 86.4645 |
| 525 | BLK | Long Term Momentum Short Term Pullback | 1067.6532 | 2026-09-02 17:09:36.381072+09:00 | long_term_momentum_short_term_pullback | active | NULL | 2026-09-02 17:09:36.381073+09:00 | LONG | 2026-09-02 | 1078.3297 |
| 526 | BNTX | Long Term Momentum Short Term Pullback | 93.2595 | 2026-09-02 17:09:36.382756+09:00 | long_term_momentum_short_term_pullback | active | NULL | 2026-09-02 17:09:36.382758+09:00 | LONG | 2026-09-02 | 94.1921 |
| 527 | BX | Long Term Momentum Short Term Pullback | 128.7642 | 2026-09-02 17:09:36.384384+09:00 | long_term_momentum_short_term_pullback | active | NULL | 2026-09-02 17:09:36.384385+09:00 | LONG | 2026-09-02 | 130.0518 |

## Schema `streamingchart`

### Sequences

| Name | Type | Start | Min | Max | Increment |
|---|---|--:|--:|--:|--:|
| `instrument_bars_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |

### Tables

#### `streamingchart.alembic_version_streamchart` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `version_num` | character varying(32) | no |  | PK |  |

**Primary key:** (`version_num`)

**Indexes**

- `alembic_version_streamchart_pkc` (primary): `CREATE UNIQUE INDEX alembic_version_streamchart_pkc ON streamingchart.alembic_version_streamchart USING btree (version_num)`

**Sample rows (up to 5)**

| `version_num` |
|---|
| 0003 |

#### `streamingchart.instrument_bars` — table

| Property | Value |
|---|---|
| Approx. rows | 274,261 |
| Exact rows | 274,261 |
| Total size | 55.9 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('streamingchart.instrument_bars_id_seq'::regclass) | PK |  |
| 2 | `ticker` | text | no |  |  |  |
| 3 | `interval` | text | no |  |  |  |
| 4 | `bar_time` | timestamp with time zone | no |  |  |  |
| 5 | `open` | numeric(18,6) | no |  |  |  |
| 6 | `high` | numeric(18,6) | no |  |  |  |
| 7 | `low` | numeric(18,6) | no |  |  |  |
| 8 | `close` | numeric(18,6) | no |  |  |  |
| 9 | `volume` | bigint | yes |  |  |  |
| 10 | `source` | text | no | 'yahoo'::text |  |  |
| 11 | `fetched_at` | timestamp with time zone | no |  |  |  |

**Primary key:** (`id`)

**Unique constraints**

- `uq_instrument_bars_tib`: (`ticker`, `interval`, `bar_time`)

**Indexes**

- `instrument_bars_pkey` (primary): `CREATE UNIQUE INDEX instrument_bars_pkey ON streamingchart.instrument_bars USING btree (id)`
- `ix_instrument_bars_ticker_interval_time`: `CREATE INDEX ix_instrument_bars_ticker_interval_time ON streamingchart.instrument_bars USING btree (ticker, "interval", bar_time)`
- `uq_instrument_bars_tib` (unique): `CREATE UNIQUE INDEX uq_instrument_bars_tib ON streamingchart.instrument_bars USING btree (ticker, "interval", bar_time)`

**Sample rows (up to 5)**

| `id` | `ticker` | `interval` | `bar_time` | `open` | `high` | `low` | `close` | `volume` | `source` | `fetched_at` |
|---|---|---|---|---|---|---|---|---|---|---|
| 222700 | ZTS | 1m | 2026-08-28 22:41:00+09:00 | 75.889999 | 75.980003 | 75.864998 | 75.910004 | 4654 | yahoo | 2026-08-30 16:36:01.133834+09:00 |
| 15 | UBER | 1m | 2026-08-28 22:44:00+09:00 | 77.570000 | 77.610001 | 77.489998 | 77.540001 | 38844 | yahoo | 2026-08-29 19:55:29.620768+09:00 |
| 222944 | ZTS | 1m | 2026-08-29 02:46:00+09:00 | 76.809998 | 76.820000 | 76.785004 | 76.785004 | 4822 | yahoo | 2026-08-30 16:36:01.133834+09:00 |
| 222987 | ZTS | 1m | 2026-08-29 03:29:00+09:00 | 77.139999 | 77.139999 | 77.105003 | 77.125000 | 4860 | yahoo | 2026-08-30 16:36:01.133834+09:00 |
| 222988 | ZTS | 1m | 2026-08-29 03:30:00+09:00 | 77.120003 | 77.120003 | 77.110001 | 77.110001 | 3214 | yahoo | 2026-08-30 16:36:01.133834+09:00 |

#### `streamingchart.replay_sessions` — table

| Property | Value |
|---|---|
| Approx. rows | 1,130 |
| Exact rows | 1,130 |
| Total size | 368.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | uuid | no |  | PK |  |
| 2 | `ticker` | text | no |  |  |  |
| 3 | `interval` | text | no |  |  |  |
| 4 | `replay_interval_seconds` | numeric(6,3) | no |  |  |  |
| 5 | `kafka_topic` | text | no |  |  |  |
| 6 | `status` | text | no |  |  |  |
| 7 | `total_slices` | integer | no |  |  |  |
| 8 | `emitted_slices` | integer | no | 0 |  |  |
| 9 | `last_sequence` | integer | no | '-1'::integer |  |  |
| 10 | `error` | text | yes |  |  |  |
| 11 | `created_at` | timestamp with time zone | no |  |  |  |
| 12 | `started_at` | timestamp with time zone | yes |  |  |  |
| 13 | `completed_at` | timestamp with time zone | yes |  |  |  |

**Primary key:** (`id`)

**Indexes**

- `replay_sessions_pkey` (primary): `CREATE UNIQUE INDEX replay_sessions_pkey ON streamingchart.replay_sessions USING btree (id)`
- `ix_replay_sessions_status_created`: `CREATE INDEX ix_replay_sessions_status_created ON streamingchart.replay_sessions USING btree (status, created_at)`

**Sample rows (up to 5)**

| `id` | `ticker` | `interval` | `replay_interval_seconds` | `kafka_topic` | `status` | `total_slices` | `emitted_slices` | `last_sequence` | `error` | `created_at` | `started_at` | `completed_at` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c8b4216a-88ce-4532-8d46-f29bd9bde4e7 | VIVO | 1m | 10.000 | paper-ticks | completed | 117 | 117 | 116 | NULL | 2026-08-30 11:10:54.750410+09:00 | 2026-08-30 11:10:56.737453+09:00 | 2026-08-30 11:30:18.562600+09:00 |
| 14ff4b56-09f6-43d7-8a40-d74237f5162a | CXAI | 1m | 10.000 | paper-ticks | completed | 119 | 119 | 118 | NULL | 2026-08-30 11:11:05.062835+09:00 | 2026-08-30 11:11:07.013441+09:00 | 2026-08-30 11:30:48.603149+09:00 |
| 483c98a7-2738-424b-80c6-3b9fe8bbd2ff | CVX | 1m | 1.000 | paper-ticks | completed | 391 | 0 | -1 | NULL | 2026-08-30 09:54:17.766989+09:00 | 2026-08-30 09:54:18.847569+09:00 | 2026-08-30 10:00:51.235623+09:00 |
| aabd024a-f5e1-4eaf-af97-a9995ef87fae | MMSI | 1m | 10.000 | paper-ticks | completed | 168 | 168 | 167 | NULL | 2026-08-30 11:11:00.290907+09:00 | 2026-08-30 11:11:00.881040+09:00 | 2026-08-30 11:38:53.262892+09:00 |
| 6ac40294-e01e-48b5-b202-f908750469d0 | LIT | 1m | 10.000 | paper-ticks | completed | 174 | 174 | 173 | NULL | 2026-08-30 11:11:00.686501+09:00 | 2026-08-30 11:11:00.891078+09:00 | 2026-08-30 11:39:53.342133+09:00 |

## Schema `symbols`

### Sequences

| Name | Type | Start | Min | Max | Increment |
|---|---|--:|--:|--:|--:|
| `exchanges_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `raw_vendor_payloads_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `symbol_aliases_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `symbol_vendor_ids_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `symbols_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `vendor_api_runs_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `vendor_sources_id_seq` | smallint | 1 | 1 | 32767 | 1 |

### Foreign key relationships

- `symbols.raw_vendor_payloads` (`vendor_api_run_id, vendor_source_id`) → `symbols.vendor_api_runs` (`id, vendor_source_id`)
- `symbols.raw_vendor_payloads` (`vendor_api_run_id`) → `symbols.vendor_api_runs` (`id`)
- `symbols.raw_vendor_payloads` (`vendor_source_id`) → `symbols.vendor_sources` (`id`)
- `symbols.symbol_aliases` (`source_payload_id`) → `symbols.raw_vendor_payloads` (`id`)
- `symbols.symbol_aliases` (`source_vendor_id`) → `symbols.vendor_sources` (`id`)
- `symbols.symbol_aliases` (`symbol_id`) → `symbols.symbols` (`id`)
- `symbols.symbol_vendor_ids` (`first_seen_payload_id`) → `symbols.raw_vendor_payloads` (`id`)
- `symbols.symbol_vendor_ids` (`first_seen_run_id`) → `symbols.vendor_api_runs` (`id`)
- `symbols.symbol_vendor_ids` (`last_seen_payload_id`) → `symbols.raw_vendor_payloads` (`id`)
- `symbols.symbol_vendor_ids` (`last_seen_run_id`) → `symbols.vendor_api_runs` (`id`)
- `symbols.symbol_vendor_ids` (`symbol_id`) → `symbols.symbols` (`id`)
- `symbols.symbol_vendor_ids` (`vendor_source_id`) → `symbols.vendor_sources` (`id`)
- `symbols.symbols` (`first_seen_payload_id`) → `symbols.raw_vendor_payloads` (`id`)
- `symbols.symbols` (`first_seen_run_id`) → `symbols.vendor_api_runs` (`id`)
- `symbols.symbols` (`last_seen_payload_id`) → `symbols.raw_vendor_payloads` (`id`)
- `symbols.symbols` (`last_seen_run_id`) → `symbols.vendor_api_runs` (`id`)
- `symbols.symbols` (`primary_exchange_id`) → `symbols.exchanges` (`id`)
- `symbols.vendor_api_runs` (`vendor_source_id`) → `symbols.vendor_sources` (`id`)

### Tables

#### `symbols.alembic_version` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `version_num` | character varying(128) | no |  | PK |  |

**Primary key:** (`version_num`)

**Indexes**

- `alembic_version_pkc` (primary): `CREATE UNIQUE INDEX alembic_version_pkc ON symbols.alembic_version USING btree (version_num)`

**Sample rows (up to 5)**

| `version_num` |
|---|
| 0003_consolidate_symbols_schema |

#### `symbols.exchanges` — table

| Property | Value |
|---|---|
| Exact rows | 6 |
| Total size | 48.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('symbols.exchanges_id_seq'::regclass) | PK |  |
| 2 | `mic` | text | no |  |  |  |
| 3 | `name` | text | no |  |  |  |
| 4 | `country_code` | character(2) | no | 'US'::bpchar |  |  |
| 5 | `timezone` | text | no | 'America/New_York'::text |  |  |
| 6 | `active` | boolean | no | true |  |  |
| 7 | `created_at` | timestamp with time zone | no | now() |  |  |
| 8 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Unique constraints**

- `exchanges_mic_unique`: (`mic`)

**Check constraints**

- `exchanges_mic_not_blank`: CHECK ((length(TRIM(BOTH FROM mic)) > 0))
- `exchanges_name_not_blank`: CHECK ((length(TRIM(BOTH FROM name)) > 0))

**Indexes**

- `exchanges_pkey` (primary): `CREATE UNIQUE INDEX exchanges_pkey ON symbols.exchanges USING btree (id)`
- `exchanges_mic_unique` (unique): `CREATE UNIQUE INDEX exchanges_mic_unique ON symbols.exchanges USING btree (mic)`

**Sample rows (up to 5)**

| `id` | `mic` | `name` | `country_code` | `timezone` | `active` | `created_at` | `updated_at` |
|---|---|---|---|---|---|---|---|
| 1 | XNYS | New York Stock Exchange | US | America/New_York | True | 2026-06-03 16:02:43.004564+09:00 | 2026-06-03 16:02:43.004564+09:00 |
| 2 | XNAS | Nasdaq Stock Market | US | America/New_York | True | 2026-06-03 16:02:43.004564+09:00 | 2026-06-03 16:02:43.004564+09:00 |
| 3 | ARCX | NYSE Arca | US | America/New_York | True | 2026-06-03 16:02:43.004564+09:00 | 2026-06-03 16:02:43.004564+09:00 |
| 4 | BATS | Cboe BZX Exchange | US | America/New_York | True | 2026-06-03 16:02:43.004564+09:00 | 2026-06-03 16:02:43.004564+09:00 |
| 5 | OTCM | OTC Markets | US | America/New_York | True | 2026-06-03 16:02:43.004564+09:00 | 2026-06-03 16:02:43.004564+09:00 |

#### `symbols.raw_vendor_payloads` — table

| Property | Value |
|---|---|
| Approx. rows | 1,156,935 |
| Exact rows | 1,157,816 |
| Total size | 667.5 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('symbols.raw_vendor_payloads_id_seq'::regclass) | PK |  |
| 2 | `vendor_source_id` | smallint | no |  |  |  |
| 3 | `vendor_api_run_id` | bigint | no |  |  |  |
| 4 | `provider_record_id` | text | yes |  |  |  |
| 5 | `provider_ticker` | text | yes |  |  |  |
| 6 | `payload` | jsonb | no |  |  |  |
| 7 | `received_at` | timestamp with time zone | no | now() |  |  |
| 8 | `created_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `raw_vendor_payloads_run_source_fk`: (`vendor_api_run_id`, `vendor_source_id`) → `symbols.vendor_api_runs` (`id`, `vendor_source_id`) — ON DELETE RESTRICT
- `raw_vendor_payloads_vendor_api_run_id_fkey`: (`vendor_api_run_id`) → `symbols.vendor_api_runs` (`id`) — ON DELETE RESTRICT
- `raw_vendor_payloads_vendor_source_id_fkey`: (`vendor_source_id`) → `symbols.vendor_sources` (`id`)

**Check constraints**

- `raw_vendor_payloads_payload_object_check`: CHECK ((jsonb_typeof(payload) = 'object'::text))
- `raw_vendor_payloads_provider_ticker_not_blank`: CHECK (((provider_ticker IS NULL) OR (length(TRIM(BOTH FROM provider_ticker)) > 0)))

**Indexes**

- `raw_vendor_payloads_pkey` (primary): `CREATE UNIQUE INDEX raw_vendor_payloads_pkey ON symbols.raw_vendor_payloads USING btree (id)`
- `raw_vendor_payloads_payload_gin_idx`: `CREATE INDEX raw_vendor_payloads_payload_gin_idx ON symbols.raw_vendor_payloads USING gin (payload)`
- `raw_vendor_payloads_run_linkage_idx`: `CREATE INDEX raw_vendor_payloads_run_linkage_idx ON symbols.raw_vendor_payloads USING btree (vendor_api_run_id, id)`
- `raw_vendor_payloads_vendor_ticker_lookup_idx`: `CREATE INDEX raw_vendor_payloads_vendor_ticker_lookup_idx ON symbols.raw_vendor_payloads USING btree (vendor_source_id, lower(provider_ticker)) WHERE (provider_ticker IS NOT NULL)`

**Sample rows (up to 5)**

| `id` | `vendor_source_id` | `vendor_api_run_id` | `provider_record_id` | `provider_ticker` | `payload` | `received_at` | `created_at` |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | AAPL | AAPL | {"cik": "0000320193", "name": "Apple Inc.", "type": "CS", "active": true, "lo... | 2026-06-07 15:21:39.724503+09:00 | 2026-06-07 15:21:39.724503+09:00 |
| 2 | 1 | 1 | BABA | BABA | {"cik": "0001577552", "name": "Alibaba Group Holding Limited American Deposit... | 2026-06-07 15:21:39.724503+09:00 | 2026-06-07 15:21:39.724503+09:00 |
| 3 | 1 | 1 | SPY | SPY | {"name": "SPDR S&P 500 ETF Trust", "type": "ETF", "active": true, "locale": "... | 2026-06-07 15:21:39.724503+09:00 | 2026-06-07 15:21:39.724503+09:00 |
| 4 | 1 | 1 | SBNY | SBNY | {"cik": "0001288784", "name": "Signature Bank", "type": "CS", "active": false... | 2026-06-07 15:21:39.724503+09:00 | 2026-06-07 15:21:39.724503+09:00 |
| 5 | 1 | 1 | META | META | {"cik": "0001326801", "name": "Meta Platforms Inc.", "type": "CS", "active": ... | 2026-06-07 15:21:39.724503+09:00 | 2026-06-07 15:21:39.724503+09:00 |

#### `symbols.symbol_aliases` — table

| Property | Value |
|---|---|
| Approx. rows | 39,725 |
| Exact rows | 39,147 |
| Total size | 8.1 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('symbols.symbol_aliases_id_seq'::regclass) | PK |  |
| 2 | `symbol_id` | bigint | no |  |  |  |
| 3 | `alias_type` | text | no |  |  |  |
| 4 | `alias_value` | text | no |  |  |  |
| 5 | `source_vendor_id` | smallint | yes |  |  |  |
| 6 | `source_payload_id` | bigint | yes |  |  |  |
| 7 | `active` | boolean | no | true |  |  |
| 8 | `valid_from` | date | yes |  |  |  |
| 9 | `valid_to` | date | yes |  |  |  |
| 10 | `created_at` | timestamp with time zone | no | now() |  |  |
| 11 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `symbol_aliases_source_payload_id_fkey`: (`source_payload_id`) → `symbols.raw_vendor_payloads` (`id`)
- `symbol_aliases_source_vendor_id_fkey`: (`source_vendor_id`) → `symbols.vendor_sources` (`id`)
- `symbol_aliases_symbol_id_fkey`: (`symbol_id`) → `symbols.symbols` (`id`) — ON DELETE CASCADE

**Check constraints**

- `symbol_aliases_alias_type_not_blank`: CHECK ((length(TRIM(BOTH FROM alias_type)) > 0))
- `symbol_aliases_alias_value_not_blank`: CHECK ((length(TRIM(BOTH FROM alias_value)) > 0))
- `symbol_aliases_valid_window_check`: CHECK (((valid_to IS NULL) OR (valid_from IS NULL) OR (valid_to >= valid_from)))

**Indexes**

- `symbol_aliases_pkey` (primary): `CREATE UNIQUE INDEX symbol_aliases_pkey ON symbols.symbol_aliases USING btree (id)`
- `symbol_aliases_symbol_idx`: `CREATE INDEX symbol_aliases_symbol_idx ON symbols.symbol_aliases USING btree (symbol_id)`
- `symbol_aliases_value_unique_idx` (unique): `CREATE UNIQUE INDEX symbol_aliases_value_unique_idx ON symbols.symbol_aliases USING btree (alias_type, lower(alias_value)) WHERE active`

**Sample rows (up to 5)**

| `id` | `symbol_id` | `alias_type` | `alias_value` | `source_vendor_id` | `source_payload_id` | `active` | `valid_from` | `valid_to` | `created_at` | `updated_at` |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | composite_figi | BBG000B9XRY4 | 1 | 1 | True | NULL | NULL | 2026-06-07 15:21:39.724503+09:00 | 2026-06-07 15:21:39.724503+09:00 |
| 2 | 1 | share_class_figi | BBG001S5N8V8 | 1 | 1 | True | NULL | NULL | 2026-06-07 15:21:39.724503+09:00 | 2026-06-07 15:21:39.724503+09:00 |
| 3 | 2 | composite_figi | BBG006G2JVL2 | 1 | 2 | True | NULL | NULL | 2026-06-07 15:21:39.724503+09:00 | 2026-06-07 15:21:39.724503+09:00 |
| 4 | 2 | share_class_figi | BBG006G2JVM1 | 1 | 2 | True | NULL | NULL | 2026-06-07 15:21:39.724503+09:00 | 2026-06-07 15:21:39.724503+09:00 |
| 5 | 3 | composite_figi | BBG000BDTBL9 | 1 | 3 | True | NULL | NULL | 2026-06-07 15:21:39.724503+09:00 | 2026-06-07 15:21:39.724503+09:00 |

#### `symbols.symbol_vendor_ids` — table

| Property | Value |
|---|---|
| Approx. rows | 12,017 |
| Exact rows | 12,017 |
| Total size | 6.4 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('symbols.symbol_vendor_ids_id_seq'::regclass) | PK |  |
| 2 | `symbol_id` | bigint | no |  |  |  |
| 3 | `vendor_source_id` | smallint | no |  |  |  |
| 4 | `vendor_symbol` | text | no |  |  |  |
| 5 | `vendor_asset_id` | text | yes |  |  |  |
| 6 | `first_seen_run_id` | bigint | yes |  |  |  |
| 7 | `first_seen_payload_id` | bigint | yes |  |  |  |
| 8 | `last_seen_run_id` | bigint | yes |  |  |  |
| 9 | `last_seen_payload_id` | bigint | yes |  |  |  |
| 10 | `active` | boolean | no | true |  |  |
| 11 | `created_at` | timestamp with time zone | no | now() |  |  |
| 12 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `symbol_vendor_ids_first_seen_payload_id_fkey`: (`first_seen_payload_id`) → `symbols.raw_vendor_payloads` (`id`)
- `symbol_vendor_ids_first_seen_run_id_fkey`: (`first_seen_run_id`) → `symbols.vendor_api_runs` (`id`)
- `symbol_vendor_ids_last_seen_payload_id_fkey`: (`last_seen_payload_id`) → `symbols.raw_vendor_payloads` (`id`)
- `symbol_vendor_ids_last_seen_run_id_fkey`: (`last_seen_run_id`) → `symbols.vendor_api_runs` (`id`)
- `symbol_vendor_ids_symbol_id_fkey`: (`symbol_id`) → `symbols.symbols` (`id`) — ON DELETE CASCADE
- `symbol_vendor_ids_vendor_source_id_fkey`: (`vendor_source_id`) → `symbols.vendor_sources` (`id`)

**Check constraints**

- `symbol_vendor_ids_vendor_symbol_not_blank`: CHECK ((length(TRIM(BOTH FROM vendor_symbol)) > 0))

**Indexes**

- `symbol_vendor_ids_pkey` (primary): `CREATE UNIQUE INDEX symbol_vendor_ids_pkey ON symbols.symbol_vendor_ids USING btree (id)`
- `symbol_vendor_ids_active_vendor_symbol_unique_idx` (unique): `CREATE UNIQUE INDEX symbol_vendor_ids_active_vendor_symbol_unique_idx ON symbols.symbol_vendor_ids USING btree (vendor_source_id, lower(vendor_symbol)) WHERE active`
- `symbol_vendor_ids_symbol_idx`: `CREATE INDEX symbol_vendor_ids_symbol_idx ON symbols.symbol_vendor_ids USING btree (symbol_id)`
- `symbol_vendor_ids_vendor_asset_unique_idx` (unique): `CREATE UNIQUE INDEX symbol_vendor_ids_vendor_asset_unique_idx ON symbols.symbol_vendor_ids USING btree (vendor_source_id, vendor_asset_id) WHERE (vendor_asset_id IS NOT NULL)`
- `symbol_vendor_ids_vendor_symbol_lookup_idx`: `CREATE INDEX symbol_vendor_ids_vendor_symbol_lookup_idx ON symbols.symbol_vendor_ids USING btree (vendor_source_id, lower(vendor_symbol))`

**Sample rows (up to 5)**

| `id` | `symbol_id` | `vendor_source_id` | `vendor_symbol` | `vendor_asset_id` | `first_seen_run_id` | `first_seen_payload_id` | `last_seen_run_id` | `last_seen_payload_id` | `active` | `created_at` | `updated_at` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 6 | 1 | A | BBG000C2V3D6 | 3 | 11 | 143 | 1211579 | True | 2026-06-07 15:23:46.708741+09:00 | 2026-09-18 07:00:00.038296+09:00 |
| 7 | 7 | 1 | AA | BBG00B3T3HD3 | 3 | 12 | 143 | 1211580 | True | 2026-06-07 15:23:46.708741+09:00 | 2026-09-18 07:00:00.038296+09:00 |
| 8 | 8 | 1 | AAA | BBG01B0JRCS6 | 3 | 13 | 143 | 1211581 | True | 2026-06-07 15:23:46.708741+09:00 | 2026-09-18 07:00:00.038296+09:00 |
| 9 | 9 | 1 | AAAA | BBG01W275XX6 | 3 | 14 | 143 | 1211582 | True | 2026-06-07 15:23:46.708741+09:00 | 2026-09-18 07:00:00.038296+09:00 |
| 10 | 10 | 1 | AAAC | BBG01YZNRVY0 | 3 | 15 | 143 | 1211583 | True | 2026-06-07 15:23:46.708741+09:00 | 2026-09-18 07:00:00.038296+09:00 |

#### `symbols.symbols` — table

| Property | Value |
|---|---|
| Approx. rows | 12,017 |
| Exact rows | 12,017 |
| Total size | 9.0 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('symbols.symbols_id_seq'::regclass) | PK |  |
| 2 | `canonical_ticker` | text | no |  |  |  |
| 3 | `name` | text | yes |  |  |  |
| 4 | `market` | text | no |  |  |  |
| 5 | `locale` | text | no |  |  |  |
| 6 | `currency` | character(3) | no | 'USD'::bpchar |  |  |
| 7 | `primary_exchange_id` | bigint | yes |  |  |  |
| 8 | `asset_class` | text | no |  |  |  |
| 9 | `security_type` | text | no | 'unknown'::text |  |  |
| 10 | `active` | boolean | no | true |  |  |
| 11 | `cik` | text | yes |  |  |  |
| 12 | `composite_figi` | text | yes |  |  |  |
| 13 | `share_class_figi` | text | yes |  |  |  |
| 14 | `first_seen_run_id` | bigint | yes |  |  |  |
| 15 | `first_seen_payload_id` | bigint | yes |  |  |  |
| 16 | `last_seen_run_id` | bigint | yes |  |  |  |
| 17 | `last_seen_payload_id` | bigint | yes |  |  |  |
| 18 | `delisted_at` | timestamp with time zone | yes |  |  |  |
| 19 | `created_at` | timestamp with time zone | no | now() |  |  |
| 20 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `symbols_first_seen_payload_id_fkey`: (`first_seen_payload_id`) → `symbols.raw_vendor_payloads` (`id`)
- `symbols_first_seen_run_id_fkey`: (`first_seen_run_id`) → `symbols.vendor_api_runs` (`id`)
- `symbols_last_seen_payload_id_fkey`: (`last_seen_payload_id`) → `symbols.raw_vendor_payloads` (`id`)
- `symbols_last_seen_run_id_fkey`: (`last_seen_run_id`) → `symbols.vendor_api_runs` (`id`)
- `symbols_primary_exchange_id_fkey`: (`primary_exchange_id`) → `symbols.exchanges` (`id`)

**Check constraints**

- `symbols_asset_class_check`: CHECK ((asset_class = ANY (ARRAY['equity'::text, 'fund'::text, 'crypto'::text, 'forex'::text, 'index'::text, 'other'::text])))
- `symbols_canonical_ticker_not_blank`: CHECK ((length(TRIM(BOTH FROM canonical_ticker)) > 0))
- `symbols_locale_not_blank`: CHECK ((length(TRIM(BOTH FROM locale)) > 0))
- `symbols_market_not_blank`: CHECK ((length(TRIM(BOTH FROM market)) > 0))
- `symbols_security_type_not_blank`: CHECK ((length(TRIM(BOTH FROM security_type)) > 0))

**Indexes**

- `symbols_pkey` (primary): `CREATE UNIQUE INDEX symbols_pkey ON symbols.symbols USING btree (id)`
- `symbols_active_canonical_ticker_unique_idx` (unique): `CREATE UNIQUE INDEX symbols_active_canonical_ticker_unique_idx ON symbols.symbols USING btree (locale, market, canonical_ticker) WHERE active`
- `symbols_active_lookup_idx`: `CREATE INDEX symbols_active_lookup_idx ON symbols.symbols USING btree (active, locale, market)`
- `symbols_canonical_ticker_lookup_idx`: `CREATE INDEX symbols_canonical_ticker_lookup_idx ON symbols.symbols USING btree (locale, market, lower(canonical_ticker))`
- `symbols_composite_figi_unique_idx` (unique): `CREATE UNIQUE INDEX symbols_composite_figi_unique_idx ON symbols.symbols USING btree (composite_figi) WHERE (composite_figi IS NOT NULL)`
- `symbols_primary_exchange_idx`: `CREATE INDEX symbols_primary_exchange_idx ON symbols.symbols USING btree (primary_exchange_id)`

**Sample rows (up to 5)**

| `id` | `canonical_ticker` | `name` | `market` | `locale` | `currency` | `primary_exchange_id` | `asset_class` | `security_type` | `active` | `cik` | `composite_figi` | `share_class_figi` | `first_seen_run_id` | `first_seen_payload_id` | `last_seen_run_id` | `last_seen_payload_id` | `delisted_at` | `created_at` | `updated_at` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | A | Agilent Technologies Inc. | stocks | us | USD | 1 | equity | common_stock | True | 0001090872 | BBG000C2V3D6 | BBG001SCTQY4 | 3 | 11 | 143 | 1211579 | NULL | 2026-06-07 15:23:46.708741+09:00 | 2026-09-18 07:00:00.038296+09:00 |
| 7 | AA | Alcoa Corporation | stocks | us | USD | 1 | equity | common_stock | True | 0001675149 | BBG00B3T3HD3 | BBG00B3T3HF1 | 3 | 12 | 143 | 1211580 | NULL | 2026-06-07 15:23:46.708741+09:00 | 2026-09-18 07:00:00.038296+09:00 |
| 8 | AAA | Alternative Access First Priority CLO Bond ETF | stocks | us | USD | 3 | fund | etf | True | 0001776878 | BBG01B0JRCS6 | BBG01B0JRCT5 | 3 | 13 | 143 | 1211581 | NULL | 2026-06-07 15:23:46.708741+09:00 | 2026-09-18 07:00:00.038296+09:00 |
| 13583 | AAC | Ares Acquisition Corporation III | stocks | us | USD | 1 | equity | common_stock | True | 0002128115 | NULL | NULL | 123 | 977559 | 143 | 1211587 | NULL | 2026-08-29 06:00:00.008768+09:00 | 2026-09-18 07:00:00.038296+09:00 |
| 4 | SBNY | Signature Bank | stocks | us | USD | 2 | equity | common_stock | False | 0001288784 | BBG000Q8GFP9 | BBG001SBCYN0 | 1 | 4 | 2 | 9 | 2023-03-13 09:00:00+09:00 | 2026-06-07 15:21:39.724503+09:00 | 2026-06-07 15:22:02.291211+09:00 |

#### `symbols.vendor_api_runs` — table

| Property | Value |
|---|---|
| Approx. rows | 69 |
| Exact rows | 96 |
| Total size | 128.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('symbols.vendor_api_runs_id_seq'::regclass) | PK |  |
| 2 | `vendor_source_id` | smallint | no |  |  |  |
| 3 | `endpoint` | text | no |  |  |  |
| 4 | `request_params` | jsonb | no | '{}'::jsonb |  |  |
| 5 | `status` | text | no |  |  |  |
| 6 | `started_at` | timestamp with time zone | no | now() |  |  |
| 7 | `finished_at` | timestamp with time zone | yes |  |  |  |
| 8 | `records_seen` | integer | no | 0 |  |  |
| 9 | `records_inserted` | integer | no | 0 |  |  |
| 10 | `records_failed` | integer | no | 0 |  |  |
| 11 | `error_message` | text | yes |  |  |  |
| 12 | `created_at` | timestamp with time zone | no | now() |  |  |
| 13 | `symbols_new` | integer | no | 0 |  |  |
| 14 | `symbols_delisted` | integer | no | 0 |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `vendor_api_runs_vendor_source_id_fkey`: (`vendor_source_id`) → `symbols.vendor_sources` (`id`)

**Unique constraints**

- `vendor_api_runs_id_source_unique`: (`id`, `vendor_source_id`)

**Check constraints**

- `vendor_api_runs_counts_check`: CHECK (((records_seen >= 0) AND (records_inserted >= 0) AND (records_failed >= 0)))
- `vendor_api_runs_endpoint_not_blank`: CHECK ((length(TRIM(BOTH FROM endpoint)) > 0))
- `vendor_api_runs_finished_after_started_check`: CHECK (((finished_at IS NULL) OR (finished_at >= started_at)))
- `vendor_api_runs_status_check`: CHECK ((status = ANY (ARRAY['running'::text, 'succeeded'::text, 'failed'::text, 'cancelled'::text])))
- `vendor_api_runs_symbols_delisted_nonneg`: CHECK ((symbols_delisted >= 0))
- `vendor_api_runs_symbols_new_nonneg`: CHECK ((symbols_new >= 0))

**Indexes**

- `vendor_api_runs_pkey` (primary): `CREATE UNIQUE INDEX vendor_api_runs_pkey ON symbols.vendor_api_runs USING btree (id)`
- `vendor_api_runs_id_source_unique` (unique): `CREATE UNIQUE INDEX vendor_api_runs_id_source_unique ON symbols.vendor_api_runs USING btree (id, vendor_source_id)`
- `vendor_api_runs_status_idx`: `CREATE INDEX vendor_api_runs_status_idx ON symbols.vendor_api_runs USING btree (status)`
- `vendor_api_runs_vendor_started_idx`: `CREATE INDEX vendor_api_runs_vendor_started_idx ON symbols.vendor_api_runs USING btree (vendor_source_id, started_at DESC)`

**Sample rows (up to 5)**

| `id` | `vendor_source_id` | `endpoint` | `request_params` | `status` | `started_at` | `finished_at` | `records_seen` | `records_inserted` | `records_failed` | `error_message` | `created_at` | `symbols_new` | `symbols_delisted` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | /v3/reference/tickers | {"mode": "fixture", "limit": 1000, "locale": "us", "market": "stocks", "fixtu... | succeeded | 2026-06-07 15:21:39.724503+09:00 | 2026-06-07 15:21:39.724503+09:00 | 5 | 5 | 0 | NULL | 2026-06-07 15:21:39.724503+09:00 | 0 | 0 |
| 2 | 1 | /v3/reference/tickers | {"mode": "fixture", "limit": 1000, "locale": "us", "market": "stocks", "fixtu... | succeeded | 2026-06-07 15:22:02.291211+09:00 | 2026-06-07 15:22:02.291211+09:00 | 5 | 5 | 0 | NULL | 2026-06-07 15:22:02.291211+09:00 | 0 | 0 |
| 3 | 1 | /v3/reference/tickers | {"mode": "live", "limit": 1000, "locale": "us", "market": "stocks"} | failed | 2026-06-07 15:23:46.708741+09:00 | 2026-06-07 15:23:46.708741+09:00 | 10000 | 10000 | 1 | Massive/Polygon rate limit exceeded | 2026-06-07 15:23:46.708741+09:00 | 0 | 0 |
| 5 | 1 | /v3/reference/tickers | {"mode": "live", "limit": 1000, "locale": "us", "market": "stocks"} | succeeded | 2026-06-07 15:34:24.430100+09:00 | 2026-06-07 15:34:24.430100+09:00 | 12767 | 12767 | 0 | NULL | 2026-06-07 15:34:24.430100+09:00 | 0 | 0 |
| 10 | 1 | /v3/reference/tickers | {"mode": "live", "limit": 1000, "locale": "us", "market": "stocks"} | succeeded | 2026-06-07 16:16:25.572506+09:00 | 2026-06-07 16:16:25.572506+09:00 | 12767 | 12767 | 0 | NULL | 2026-06-07 16:16:25.572506+09:00 | 0 | 0 |

#### `symbols.vendor_sources` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 48.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | smallint | no | nextval('symbols.vendor_sources_id_seq'::regclass) | PK |  |
| 2 | `code` | text | no |  |  |  |
| 3 | `name` | text | no |  |  |  |
| 4 | `base_url` | text | yes |  |  |  |
| 5 | `created_at` | timestamp with time zone | no | now() |  |  |
| 6 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`id`)

**Unique constraints**

- `vendor_sources_code_unique`: (`code`)

**Check constraints**

- `vendor_sources_code_not_blank`: CHECK ((length(TRIM(BOTH FROM code)) > 0))
- `vendor_sources_name_not_blank`: CHECK ((length(TRIM(BOTH FROM name)) > 0))

**Indexes**

- `vendor_sources_pkey` (primary): `CREATE UNIQUE INDEX vendor_sources_pkey ON symbols.vendor_sources USING btree (id)`
- `vendor_sources_code_unique` (unique): `CREATE UNIQUE INDEX vendor_sources_code_unique ON symbols.vendor_sources USING btree (code)`

**Sample rows (up to 5)**

| `id` | `code` | `name` | `base_url` | `created_at` | `updated_at` |
|---|---|---|---|---|---|
| 1 | massive | Massive / Polygon | https://api.polygon.io | 2026-06-03 16:02:43.004564+09:00 | 2026-06-03 16:02:43.004564+09:00 |

## Schema `youtube`

### Sequences

| Name | Type | Start | Min | Max | Increment |
|---|---|--:|--:|--:|--:|
| `distillations_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |
| `episodes_id_seq` | bigint | 1 | 1 | 9223372036854775807 | 1 |

### Foreign key relationships

- `youtube.distillations` (`episode_id`) → `youtube.episodes` (`id`)

### Tables

#### `youtube.alembic_version` — table

| Property | Value |
|---|---|
| Exact rows | 1 |
| Total size | 24.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `version_num` | character varying(32) | no |  | PK |  |

**Primary key:** (`version_num`)

**Indexes**

- `alembic_version_pkc` (primary): `CREATE UNIQUE INDEX alembic_version_pkc ON youtube.alembic_version USING btree (version_num)`

**Sample rows (up to 5)**

| `version_num` |
|---|
| 0008_youtube_schema |

#### `youtube.distillations` — table

| Property | Value |
|---|---|
| Approx. rows | 788 |
| Exact rows | 853 |
| Total size | 37.3 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('youtube.distillations_id_seq'::regclass) | PK |  |
| 2 | `episode_id` | bigint | no |  |  |  |
| 3 | `model` | text | no |  |  |  |
| 4 | `prompt_version` | text | no |  |  |  |
| 5 | `summary` | text | no |  |  |  |
| 6 | `key_topics` | jsonb | no | '[]'::jsonb |  |  |
| 7 | `segments` | jsonb | no | '[]'::jsonb |  |  |
| 8 | `token_usage` | jsonb | yes |  |  |  |
| 9 | `is_current` | boolean | no | true |  |  |
| 10 | `created_at` | timestamp with time zone | no | now() |  |  |
| 12 | `request_payload` | jsonb | no | '{}'::jsonb |  |  |
| 13 | `response_payload` | jsonb | no | '{}'::jsonb |  |  |
| 14 | `request_id` | text | yes |  |  |  |

**Primary key:** (`id`)

**Foreign keys**

- `distillations_episode_id_fkey`: (`episode_id`) → `youtube.episodes` (`id`) — ON DELETE CASCADE

**Unique constraints**

- `distillations_episode_id_model_prompt_version_key`: (`episode_id`, `model`, `prompt_version`)

**Indexes**

- `distillations_pkey` (primary): `CREATE UNIQUE INDEX distillations_pkey ON youtube.distillations USING btree (id)`
- `distillations_episode_id_model_prompt_version_key` (unique): `CREATE UNIQUE INDEX distillations_episode_id_model_prompt_version_key ON youtube.distillations USING btree (episode_id, model, prompt_version)`

**Sample rows (up to 5)**

| `id` | `episode_id` | `model` | `prompt_version` | `summary` | `key_topics` | `segments` | `token_usage` | `is_current` | `created_at` | `request_payload` | `response_payload` | `request_id` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | phi4 | v1 | **Leaders Podcast Transcript Summary** 1. **Introduction and Host Introductio... | ["Introduction and Host Introduction", "Amanda Staveley's Background", "Build... | [{"role": "host", "speaker": "Francine Lacqua", "summary": "Introduces hersel... | {"total_tokens": 11818, "prompt_tokens": 8450, "completion_tokens": 3368} | True | 2026-08-03 16:46:37.299513+09:00 | {} | {} | NULL |
| 2 | 2 | phi4 | v1 | **Daybreak Asia Podcast Transcript Summary** 1. **Yen Intervention**:     - *... | ["Yen Intervention", "Economic Analysis by Louise Louu", "Fed Uncertainty and... | [{"role": "North Asia CIO for Namora International Wealth Management", "speak... | {"total_tokens": 10011, "prompt_tokens": 6994, "completion_tokens": 3017} | True | 2026-08-03 16:48:43.094855+09:00 | {} | {} | NULL |
| 3 | 4 | phi4 | v1 | ### Chunk 1 **Bloomberg Weekend Podcast Transcript Summary (August 2, 2020)**... | ["Iran and U.S. Military Actions", "Domestic Incidents in the U.S.", "Interna... | [{"role": "host", "speaker": "Christina Ruffini", "summary": "Welcomes listen... | {"total_tokens": 62900, "prompt_tokens": 49284, "completion_tokens": 13616} | True | 2026-08-03 17:08:21.756682+09:00 | {} | {} | NULL |
| 43 | 87 | phi4 | v1 | ### Chunk 1 **Bloomberg Intelligence Podcast Transcript Summary** 1. **Palant... | ["Retail Strategy", "Caterpillar Earnings and AI Capex", "Capacity Expansion ... | [{"role": "host", "speaker": "Host", "summary": "Discusses the concept of hap... | {"total_tokens": 11363, "prompt_tokens": 8567, "completion_tokens": 2796} | True | 2026-08-05 06:10:11.028119+09:00 | {} | {} | NULL |
| 8 | 12 | phi4 | v1 | **Governors' Roundtable on State Governance and Policy (Date Unknown) & Podca... | ["State Power and Accountability", "Education and Policy Adoption", "Common I... | [{"role": "participants", "speaker": "Governors", "summary": "Discussion on s... | {"total_tokens": 7766, "prompt_tokens": 5606, "completion_tokens": 2160} | True | 2026-08-03 17:19:47.691782+09:00 | {} | {} | NULL |

#### `youtube.episodes` — table

| Property | Value |
|---|---|
| Approx. rows | 2,109 |
| Exact rows | 2,109 |
| Total size | 30.1 MB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `id` | bigint | no | nextval('youtube.episodes_id_seq'::regclass) | PK |  |
| 2 | `video_id` | text | no |  |  |  |
| 3 | `channel_slug` | text | no | 'allin'::text |  |  |
| 4 | `title` | text | yes |  |  |  |
| 5 | `published_at` | timestamp with time zone | yes |  |  |  |
| 6 | `source_url` | text | no |  |  |  |
| 7 | `thumbnail_url` | text | yes |  |  |  |
| 8 | `description` | text | yes |  |  |  |
| 9 | `duration_seconds` | integer | yes |  |  |  |
| 10 | `transcript_language` | text | yes |  |  |  |
| 11 | `transcript_source` | text | yes |  |  |  |
| 12 | `content_hash` | text | yes |  |  |  |
| 13 | `raw_text` | text | yes |  |  |  |
| 14 | `status` | text | no | 'discovered'::text |  |  |
| 15 | `attempts` | integer | no | 0 |  |  |
| 16 | `last_error` | text | yes |  |  |  |
| 17 | `discovered_at` | timestamp with time zone | no | now() |  |  |
| 18 | `fetched_at` | timestamp with time zone | yes |  |  |  |
| 19 | `distilled_at` | timestamp with time zone | yes |  |  |  |
| 20 | `distill_job_id` | text | yes |  |  |  |
| 21 | `distill_attempts` | integer | no | 0 |  |  |

**Primary key:** (`id`)

**Unique constraints**

- `episodes_video_id_key`: (`video_id`)

**Indexes**

- `episodes_pkey` (primary): `CREATE UNIQUE INDEX episodes_pkey ON youtube.episodes USING btree (id)`
- `episodes_video_id_key` (unique): `CREATE UNIQUE INDEX episodes_video_id_key ON youtube.episodes USING btree (video_id)`
- `ix_allin_episode_content_hash`: `CREATE INDEX ix_allin_episode_content_hash ON youtube.episodes USING btree (content_hash) WHERE (content_hash IS NOT NULL)`
- `ix_allin_episode_published`: `CREATE INDEX ix_allin_episode_published ON youtube.episodes USING btree (published_at)`
- `ix_allin_episode_status_published`: `CREATE INDEX ix_allin_episode_status_published ON youtube.episodes USING btree (status, published_at DESC)`

**Sample rows (up to 5)**

| `id` | `video_id` | `channel_slug` | `title` | `published_at` | `source_url` | `thumbnail_url` | `description` | `duration_seconds` | `transcript_language` | `transcript_source` | `content_hash` | `raw_text` | `status` | `attempts` | `last_error` | `discovered_at` | `fetched_at` | `distilled_at` | `distill_job_id` | `distill_attempts` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 223 | 5WCN8NG2yzI | markets | Smashburger CEO on Franchising, Cyclospora Outbreak and Pricing | 2026-08-07 00:15:14+09:00 | https://www.youtube.com/watch?v=5WCN8NG2yzI | https://i2.ytimg.com/vi/5WCN8NG2yzI/hqdefault.jpg | Smashburger CEO Jim Sullivan explains why the restaurant chain is doubling do... | 350 | NULL | NULL | NULL | NULL | skipped | 0 | below 600s minimum (350s) | 2026-08-07 06:00:03.928940+09:00 | NULL | NULL | NULL | 0 |
| 38 | wcV0SRPFK9s | allin | The Fight Over Open Source AI, Anthropic's $1.5B Payout, NYC Socialists: Evic... | 2026-07-25 06:04:37+09:00 | https://www.youtube.com/watch?v=wcV0SRPFK9s | https://i4.ytimg.com/vi/wcV0SRPFK9s/hqdefault.jpg | (0:00) Bestie intros! (0:18) The fight to save open source AI: Kimi K3 panic,... | 5623 | en | transcriptapi | 0e00af0a1c4c2028d91b3fb49728466ed306703c14cf5ce559d5032751edc357 | All right, everybody. Welcome back. Episode 282 of the world's greatest podca... | done | 4 | NULL | 2026-08-03 16:43:23.060275+09:00 | 2026-08-03 16:44:03.679875+09:00 | 2026-08-03 19:14:48.374184+09:00 | NULL | 0 |
| 3 | t-28WFzzGfc | bloombergpodcasts | Bloomberg News Now: FIFA Deal Draws Criticism | 2026-08-03 03:57:17+09:00 | https://www.youtube.com/watch?v=t-28WFzzGfc | https://i1.ytimg.com/vi/t-28WFzzGfc/hqdefault.jpg | Bloomberg NewsNow with Monica Rix discusses Trump Holds Off Iran Attack on Ho... | 312 | NULL | NULL | NULL | NULL | skipped | 0 | below 600s minimum (312s) | 2026-08-03 16:43:23.060275+09:00 | NULL | NULL | NULL | 0 |
| 6 | pGgOnClFVdo | bloombergpodcasts | Trump Pushes Major Dulles Makeover | 2026-08-03 00:57:56+09:00 | https://www.youtube.com/watch?v=pGgOnClFVdo | https://i1.ytimg.com/vi/pGgOnClFVdo/hqdefault.jpg | Bloomberg CityLab's Kriston Capps says a proposed $20 billion overhaul of Was... | 435 | NULL | NULL | NULL | NULL | skipped | 0 | below 600s minimum (435s) | 2026-08-03 16:43:23.060275+09:00 | NULL | NULL | NULL | 0 |
| 2 | uNMgwWGj5NE | bloombergpodcasts | First US-Japan Joint Yen Intervention in 15 Years Sparks Advance \| Bloomberg... | 2026-08-03 11:39:32+09:00 | https://www.youtube.com/watch?v=uNMgwWGj5NE | https://i2.ytimg.com/vi/uNMgwWGj5NE/hqdefault.jpg | Business and finance news from the Asia-Pacific. The yen advanced sharply on ... | 1012 | asr-en | transcriptapi | d932f7f8c41192826f74da4da1b64e5e62721c9cec54a71ce5fee994a5f63b97 | Bloomberg Audio Studios podcasts radio news. >> Welcome to the Daybreak Asia ... | done | 0 | NULL | 2026-08-03 16:43:23.060275+09:00 | 2026-08-03 16:43:38.755380+09:00 | 2026-08-03 16:49:19.835100+09:00 | NULL | 0 |

#### `youtube.ingest_runs` — table

| Property | Value |
|---|---|
| Approx. rows | 41 |
| Exact rows | 46 |
| Total size | 32.0 KB |

**Columns**

| # | Column | Type | Nullable | Default | Notes | Description |
|--:|---|---|:--:|---|---|---|
| 1 | `run_date` | date | no |  | PK |  |
| 2 | `status` | text | no |  |  |  |
| 3 | `episodes_discovered` | integer | no | 0 |  |  |
| 4 | `transcripts_fetched` | integer | no | 0 |  |  |
| 5 | `distilled` | integer | no | 0 |  |  |
| 6 | `reprocessed` | integer | no | 0 |  |  |
| 7 | `failures` | integer | no | 0 |  |  |
| 8 | `last_heartbeat` | timestamp with time zone | yes |  |  |  |
| 9 | `notes` | jsonb | yes |  |  |  |
| 10 | `created_at` | timestamp with time zone | no | now() |  |  |
| 11 | `updated_at` | timestamp with time zone | no | now() |  |  |

**Primary key:** (`run_date`)

**Indexes**

- `ingest_runs_pkey` (primary): `CREATE UNIQUE INDEX ingest_runs_pkey ON youtube.ingest_runs USING btree (run_date)`

**Sample rows (up to 5)**

| `run_date` | `status` | `episodes_discovered` | `transcripts_fetched` | `distilled` | `reprocessed` | `failures` | `last_heartbeat` | `notes` | `created_at` | `updated_at` |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-06 | success | 24 | 14 | 14 | 0 | 0 | 2026-09-06 19:57:51.917798+09:00 | {"new": 24, "crawled": 80} | 2026-09-06 18:59:59.488568+09:00 | 2026-09-06 19:57:51.917912+09:00 |
| 2026-09-04 | success | 66 | 32 | 32 | 0 | 1 | 2026-09-04 21:23:18.608633+09:00 | {"new": 66, "crawled": 80} | 2026-09-04 18:59:59.141788+09:00 | 2026-09-04 21:23:18.608693+09:00 |
| 2026-08-18 | success | 71 | 28 | 28 | 0 | 0 | 2026-08-19 08:29:31.868690+09:00 | {"new": 71, "crawled": 80} | 2026-08-19 05:59:59.919940+09:00 | 2026-08-19 08:29:31.868734+09:00 |
| 2026-08-03 | success | 60 | 0 | 0 | 0 | 0 | 2026-08-04 06:00:03.602718+09:00 | {"new": 15, "crawled": 41} | 2026-08-03 16:43:19.326727+09:00 | 2026-08-04 06:00:03.602802+09:00 |
| 2026-08-04 | success | 16 | 0 | 0 | 0 | 0 | 2026-08-05 06:00:05.292042+09:00 | {"new": 16, "crawled": 41} | 2026-08-05 05:59:59.608011+09:00 | 2026-08-05 06:00:05.292085+09:00 |

