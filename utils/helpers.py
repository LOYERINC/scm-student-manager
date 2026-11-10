"""Calculate statistics for validated students or legacy score mappings."""

from collections.abc import Iterable, Mapping
from statistics import mean, median

from students import Student, validate_score

StudentRecord = Student | Mapping[str, object]


def _scores(students: Iterable[StudentRecord]) -> list[float]:
    """Validate scores once per calculation without mutating records."""
    scores = [validate_score(item.score if isinstance(item, Student)
                             else item["score"]) for item in students]
    if not scores:
        raise ValueError("At least one student is required")
    return scores


def highest_score(students: Iterable[StudentRecord]) -> float:
    """Return the highest score; empty input raises ValueError."""
    return max(_scores(students))


def lowest_score(students: Iterable[StudentRecord]) -> float:
    """Return the lowest score; empty input raises ValueError."""
    return min(_scores(students))


def average_score(students: Iterable[StudentRecord]) -> float:
    """Return the arithmetic mean; empty input raises ValueError."""
    return mean(_scores(students))


def median_score(students: Iterable[StudentRecord]) -> float:
    """Return the middle score (mean of the middle pair for even counts)."""
    return median(_scores(students))


def score_summary(students: Iterable[StudentRecord]) -> dict[str, float | int | None]:
    """Return count and statistics, using None when no scores exist."""
    records = list(students)
    if not records:
        return dict(count=0, highest=None, lowest=None, average=None, median=None)
    scores = _scores(records)
    return dict(count=len(scores), highest=max(scores), lowest=min(scores),
                average=mean(scores), median=median(scores))
