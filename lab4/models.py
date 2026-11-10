"""Check the data before it is saved."""

from decimal import Decimal, InvalidOperation
from math import isfinite


def student_record(data: dict) -> dict:
    """Check a student name and score."""
    name, score = data.get("name"), data.get("score")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("A name is needed.")
    if isinstance(score, bool) or not isinstance(score, (int, float)):
        raise ValueError("The score must be a number.")
    if not 0 <= score <= 100 or not isfinite(score):
        raise ValueError("The score must be from 0 to 100.")
    return {"name": name.strip(), "score": float(score)}


def stock_record(data: dict) -> dict:
    """Check an item name, quantity, and price."""
    name, quantity = data.get("item_name"), data.get("quantity")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("An item name is needed.")
    if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity < 0:
        raise ValueError("Quantity must be a whole number, zero or more.")
    try:
        price = Decimal(str(data.get("price")))
    except InvalidOperation as error:
        raise ValueError("Price must be a number.") from error
    if not price.is_finite() or price < 0:
        raise ValueError("Price must be zero or more.")
    return {"item_name": name.strip(), "quantity": quantity, "price": str(price)}
