"""Validated student data and reusable record-loading functions.

Only standard-library features are used, targeting Python 3.12 and later.
"""

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from math import isfinite


def validate_score(score: object) -> float:
    """Return a finite 0-100 score; reject booleans and numeric strings."""
    if isinstance(score, bool) or not isinstance(score, (int, float)):
        raise ValueError("Score must be a number between 0 and 100")
    if not 0 <= score <= 100 or not isfinite(score):
        raise ValueError("Score must be a finite number between 0 and 100")
    return float(score)


@dataclass(frozen=True, slots=True)
class Student:
    """An immutable student with a trimmed name and a validated score."""

    name: str
    score: float

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Student name must be a non-empty string")
        # frozen records require object.__setattr__ during initialization only.
        object.__setattr__(self, "name", self.name.strip())
        object.__setattr__(self, "score", validate_score(self.score))


def load_students(records: Iterable[Mapping[str, object]]) -> list[Student]:
    """Validate raw records atomically; an empty collection is valid.

    Report the one-based record number when a field is missing or invalid.
    No partially loaded list is returned on failure.
    """
    students = []
    for index, record in enumerate(records, start=1):
        try:
            students.append(Student(name=record["name"], score=record["score"]))
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"Invalid student record {index}: {exc}") from exc
    return students


def sample_students() -> list[Student]:
    """Build a fresh sample list so callers do not share mutable list state."""
    return load_students([
        {"name": "Amina Yusuf", "score": 85},
        {"name": "David Okafor", "score": 72},
        {"name": "Grace Bello", "score": 94},
        {"name": "Musa Ibrahim", "score": 68},
        {"name": "Tola Adeyemi", "score": 81},
    ])


STUDENTS = sample_students()
