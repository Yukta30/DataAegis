"""Airflow DAG: DataAegis quality checks (demo)."""

from __future__ import annotations

from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.bash import BashOperator


default_args = {
    "owner": "dataaegis",
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="dataaegis_quality_checks",
    default_args=default_args,
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    tags=["dataaegis", "quality"],
) as dag:
    run_validations = BashOperator(
        task_id="run_validations",
        bash_command="python -m dataaegis.run_validations",
    )

    run_validations
