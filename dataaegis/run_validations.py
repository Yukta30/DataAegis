"""Run Great Expectations validations against the warehouse.

This script programmatically defines a minimal validation suite to keep the repo
portable (no heavy GE project scaffolding required).

In production, you'd store suites in version control and integrate with orchestration.
"""

from __future__ import annotations

import os
from datetime import datetime, timezone, timedelta

import click
import great_expectations as gx

from dataaegis.notifications import notify


def _make_pg_conn_str() -> str:
    host = os.getenv("PGHOST", "localhost")
    port = int(os.getenv("PGPORT", "5432"))
    user = os.getenv("PGUSER", "dataaegis")
    pwd = os.getenv("PGPASSWORD", "dataaegis")
    db = os.getenv("PGDATABASE", "warehouse")
    return f"postgresql+psycopg2://{user}:{pwd}@{host}:{port}/{db}"


@click.command()
def main() -> None:
    context = gx.get_context()
    datasource = context.sources.add_sql(
        name="warehouse",
        connection_string=_make_pg_conn_str(),
    )

    asset = datasource.add_table_asset(name="events_asset", table_name="events")
    batch_request = asset.build_batch_request()

    suite = context.add_expectation_suite(expectation_suite_name="events_basic_suite")

    # Basic data quality expectations
    suite.add_expectation(
        gx.expectations.ExpectColumnValuesToNotBeNull(column="event_id")
    )
    suite.add_expectation(
        gx.expectations.ExpectColumnValuesToBeUnique(column="event_id")
    )
    suite.add_expectation(
        gx.expectations.ExpectColumnValuesToBeInSet(column="event_type", value_set=["view", "click", "purchase"])
    )
    suite.add_expectation(
        gx.expectations.ExpectColumnValuesToBeBetween(column="amount", min_value=0.0, max_value=1_000_000.0)
    )

    # Freshness check (simple): max(ts) within last 48 hours
    suite.add_expectation(
        gx.expectations.ExpectColumnMaxToBeBetween(
            column="ts",
            min_value=(datetime.now(timezone.utc) - timedelta(hours=48)).isoformat(),
            max_value=(datetime.now(timezone.utc) + timedelta(minutes=5)).isoformat(),
            parse_strings_as_datetimes=True,
        )
    )

    validator = context.get_validator(batch_request=batch_request, expectation_suite=suite)
    results = validator.validate()

    if not results["success"]:
        notify("❌ DataAegis validation failed for warehouse.events. Check Great Expectations results.")
        raise SystemExit(1)

    print("✅ DataAegis validations passed.")


if __name__ == "__main__":
    main()
