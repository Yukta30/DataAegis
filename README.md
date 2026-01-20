# DataAegis — Data Reliability & Observability Framework (Local Demo)

Portfolio-ready scaffold for data reliability:
- Great Expectations data validation suites
- Airflow DAG for scheduled checks + SLA-style freshness checks
- Sample "warehouse" in Postgres
- Slack webhook notifier (safe stub)

## Quickstart
```bash
docker compose up -d
python -m dataaegis.seed_data
python -m dataaegis.run_validations
```

Airflow UI: http://localhost:8080 (creds in docker-compose)

## What to talk about in interviews
- Freshness SLAs and alert routing
- Schema drift detection strategy
- Backfill/replay approach for failed partitions
- "Stop-the-line" quality gates

License: MIT
