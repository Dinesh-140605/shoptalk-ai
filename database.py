
import sqlite3
import time
from pathlib import Path

# Database file location
DB = Path(__file__).resolve().parent / "shop.db"

# Allowed SQLite operations
ALLOWED = {
    sqlite3.SQLITE_SELECT,
    sqlite3.SQLITE_READ,
    sqlite3.SQLITE_FUNCTION,
    sqlite3.SQLITE_RECURSIVE
}


def connect():
    # Layer 1: Open database in read-only mode
    return sqlite3.connect(
        f"{DB.as_uri()}?mode=ro",
        uri=True
    )


def get_schema():
    # Retrieve database table structures
    conn = connect()

    try:
        rows = conn.execute(
            "SELECT sql FROM sqlite_master WHERE type='table'"
        ).fetchall()

        return "\n".join(r[0] for r in rows if r[0])

    finally:
        conn.close()


def validate(sql):
    # Layer 2: Validate SQL query
    sql = sql.strip().rstrip(";").strip()

    if not sql.lower().startswith(("select", "with")) or ";" in sql:
        raise ValueError(
            "Only a single SELECT query is allowed."
        )

    return sql


def run_query(sql, timeout=5):
    sql = validate(sql)

    conn = connect()

    # Layer 3: SQLite authorizer
    conn.set_authorizer(
        lambda action, *_: (
            sqlite3.SQLITE_OK
            if action in ALLOWED
            else sqlite3.SQLITE_DENY
        )
    )

    start = time.time()

    # Stop long-running queries
    conn.set_progress_handler(
        lambda: time.time() - start > timeout,
        1000
    )

    try:
        cur = conn.execute(sql)

        columns = [d[0] for d in cur.description]

        return columns, cur.fetchmany(500)

    finally:
        conn.close()
