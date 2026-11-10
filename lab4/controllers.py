"""Use the data to make the score and stock results."""

from decimal import Decimal
from statistics import mean, median
from models import student_record, stock_record
from storage import read_records, save_record


def summary() -> dict:
    """Find the same results as the Lab 2 and Lab 3 apps."""
    students = read_records("students")
    stock = read_records("inventory")
    scores = [row["score"] for row in students]
    return {
        "highest": max(scores) if scores else None,
        "lowest": min(scores) if scores else None,
        "average": mean(scores) if scores else None,
        "median": median(scores) if scores else None,
        "stock_value": str(sum((Decimal(row["price"]) * row["quantity"] for row in stock), Decimal("0"))),
    }


def save(kind: str, data: dict) -> None:
    """Check a row, then pass it to the database."""
    if kind == "students":
        save_record(kind, student_record(data))
    elif kind == "inventory":
        save_record(kind, stock_record(data))
    else:
        raise ValueError("Unknown table.")
