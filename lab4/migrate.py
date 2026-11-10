"""Move the saved CSV data into SQLite once."""

import csv
from contextlib import closing
from pathlib import Path
from models import student_record, stock_record
from storage import connect, create_tables


def migrate() -> None:
    """Load both CSV files in one step. Keep later edits on each restart."""
    create_tables()
    with closing(connect()) as db, db:
        if db.execute("SELECT 1 FROM migrations WHERE name='csv-v1'").fetchone():
            return
        folder = Path(__file__).parent / "data"
        with (folder / "students.csv").open(newline="") as source:
            students = [student_record({"name": row["name"], "score": float(row["score"])}) for row in csv.DictReader(source)]
        with (folder / "inventory.csv").open(newline="") as source:
            stock = [stock_record({"item_name": row["item_name"], "quantity": int(row["quantity"]), "price": row["price"]}) for row in csv.DictReader(source)]
        # Commit both lists together so a bad file cannot leave half the data.
        db.executemany("INSERT INTO students VALUES (:name, :score)", students)
        db.executemany("INSERT INTO inventory VALUES (:item_name, :quantity, :price)", stock)
        db.execute("INSERT INTO migrations VALUES ('csv-v1')")
        print(f"Moved {len(students)} students and {len(stock)} stock items into SQLite.", flush=True)


if __name__ == "__main__":
    migrate()
