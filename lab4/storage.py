"""Read and write the SQLite database."""

import os
import sqlite3
from contextlib import closing
from pathlib import Path

DB_PATH = Path(os.environ.get("DB_PATH", "data/school.db"))


def connect() -> sqlite3.Connection:
    """Open the database and return rows with field names."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def create_tables() -> None:
    """Make the tables if this is the first run."""
    with closing(connect()) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS students (name TEXT PRIMARY KEY, score REAL NOT NULL CHECK(score BETWEEN 0 AND 100))")
        db.execute("CREATE TABLE IF NOT EXISTS inventory (item_name TEXT PRIMARY KEY, quantity INTEGER NOT NULL CHECK(quantity >= 0), price TEXT NOT NULL)")
        db.execute("CREATE TABLE IF NOT EXISTS migrations (name TEXT PRIMARY KEY)")


def read_records(kind: str) -> list[dict]:
    """Read all records from a known table."""
    if kind not in ("students", "inventory"):
        raise ValueError("Unknown table.")
    with closing(connect()) as db:
        return [dict(row) for row in db.execute(f"SELECT * FROM {kind} ORDER BY rowid")]


def save_record(kind: str, data: dict) -> None:
    """Add a record or update one with the same name."""
    with closing(connect()) as db, db:
        if kind == "students":
            db.execute("INSERT INTO students VALUES (?, ?) ON CONFLICT(name) DO UPDATE SET score=excluded.score", (data["name"], data["score"]))
        elif kind == "inventory":
            db.execute("INSERT INTO inventory VALUES (?, ?, ?) ON CONFLICT(item_name) DO UPDATE SET quantity=excluded.quantity, price=excluded.price", (data["item_name"], data["quantity"], data["price"]))
        else:
            raise ValueError("Unknown table.")
