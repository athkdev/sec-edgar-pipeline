# SEC EDGAR pipeline

A small Python ETL pipeline that pulls **company XBRL facts** from the [SEC EDGAR API](https://www.sec.gov/edgar/sec-api-documentation), normalizes a fixed set of metrics, and loads them into **PostgreSQL**.

## What it does

1. **Extract** — Fetches `companyfacts` JSON for a configured CIK from `data.sec.gov` and caches it under `s3-bucket/raw/` (a local directory; not AWS S3).
2. **Transform** — Reads the cached JSON, selects IFRS tags from `facts['ifrs-full']` using the **CAD** unit series, and builds row-oriented records for load.
3. **Load** — Ensures `companies` and `historical_data` tables exist, inserts the company row (if missing), and bulk-inserts historical facts with idempotent `ON CONFLICT DO NOTHING` semantics.

## Requirements

- Python **3.9+**
- **PostgreSQL** reachable via a [libpq connection URI](https://www.postgresql.org/docs/current/libpq-connect.html#LIBPQ-CONNSTRING) (used by `psycopg2`)
- Network access to `data.sec.gov`

## Setup

```bash
cd sec-edgar-pipeline
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -U pip
pip install -e .
```

Copy the environment template and fill in values:

```bash
cp .env.example .env
```

## Configuration

| Variable               | Purpose                                                                                                                                            |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| `USER_AGENT`           | HTTP `User-Agent` for SEC requests. Must identify you (name and contact) per [SEC fair access](https://www.sec.gov/os/webmaster-faq#code-support). |
| `CIK_NUMBER`           | Company CIK (zero-padded string as stored in filings, e.g. `0001086888`).                                                                          |
| `COMPANY_NAME`         | Display name stored in `companies`.                                                                                                                |
| `INDUSTRY`             | Optional industry string for `companies`.                                                                                                          |
| `COUNTRY`              | Country for `companies` (required column in schema).                                                                                               |
| `CURRENCY`             | Default currency metadata for `companies` (defaults to `USD` in DDL if omitted).                                                                   |
| `DB_CONNECTION_STRING` | PostgreSQL URL, e.g. `postgresql://user:pass@localhost:5432/dbname`.                                                                               |

## Usage

Run the full pipeline from the **repository root** so relative paths (`s3-bucket/raw`, `.env`) resolve consistently:

```bash
python -m src.main
```

The extract step skips the download if `s3-bucket/raw/<CIK_NUMBER>.json` already exists.

## Project layout

```
sec-edgar-pipeline/
├── pyproject.toml          # Package metadata and dependencies
├── sql/
│   └── queries.py          # DDL and DML SQL strings
├── src/
│   ├── main.py             # Orchestrates extract → transform → load
│   ├── extract/
│   │   └── extract_edgar.py
│   ├── transform/
│   │   └── transform_sec_data.py
│   └── load/
│       └── load_to_postgres.py
└── s3-bucket/raw/          # Local JSON cache (gitignored)
```

## Transform behavior (current scope)

The transformer is **opinionated** for demonstration:

- Metrics: `AccruedIncome`, `Assets`, `Liabilities`, `Equity`, `InsuranceRevenue`
- Taxonomy slice: `ifrs-full`
- Units: **`CAD`** only

Companies using other taxonomies, units, or tags will need code or configuration changes in `src/transform/transform_sec_data.py`.
