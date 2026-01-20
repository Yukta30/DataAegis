"""Seed sample warehouse tables for validations."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

import click
import pandas as pd

from dataaegis.db import conn


@click.command()
@click.option("--rows", default=2000, show_default=True)
def main(rows: int) -> None:
    """Create a sample events table with a few intentionally 'bad' rows."""
    now = datetime.now(timezone.utc)
    df = pd.DataFrame(
        {
            "event_id": [f"e_{i}" for i in range(rows)],
            "user_id": [f"user_{i % 250}" for i in range(rows)],
            "event_type": ["view", "click", "purchase"] * (rows // 3) + ["view"] * (rows % 3),
            "ts": [now - timedelta(minutes=i % 1440) for i in range(rows)],
            "amount": [0.0 if i % 20 else -5.0 for i in range(rows)],  # some negative amounts as 'bad'
        }
    )

    with conn() as c, c.cursor() as cur:
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS events (
              event_id TEXT PRIMARY KEY,
              user_id TEXT NOT NULL,
              event_type TEXT NOT NULL,
              ts TIMESTAMPTZ NOT NULL,
              amount DOUBLE PRECISION NOT NULL
            );
            """
        )
        # Upsert-ish: truncate for demo simplicity
        cur.execute("TRUNCATE TABLE events;")
        for _, r in df.iterrows():
            cur.execute(
                "INSERT INTO events(event_id,user_id,event_type,ts,amount) VALUES (%s,%s,%s,%s,%s)",
                (r["event_id"], r["user_id"], r["event_type"], r["ts"], float(r["amount"])),
            )
    click.echo(f"Seeded {rows} rows into Postgres table warehouse.events")


if __name__ == "__main__":
    main()
