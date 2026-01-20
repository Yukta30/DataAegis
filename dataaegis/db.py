"""Database utilities for DataAegis."""

from __future__ import annotations

import os
import psycopg2


def conn():
    """Create a Postgres connection using env vars with sensible defaults."""
    return psycopg2.connect(
        host=os.getenv("PGHOST", "localhost"),
        port=int(os.getenv("PGPORT", "5432")),
        user=os.getenv("PGUSER", "dataaegis"),
        password=os.getenv("PGPASSWORD", "dataaegis"),
        dbname=os.getenv("PGDATABASE", "warehouse"),
    )
