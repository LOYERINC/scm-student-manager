"""Display student records and summary statistics in a readable table."""

from collections.abc import Iterable

from students import STUDENTS, Student
from utils.helpers import score_summary


def format_report(students: Iterable[Student]) -> str:
    """Build console output separately from printing, including empty input."""
    records = list(students)
    lines = ["Student Score Manager | v1.1", "=" * 42]
    if not records:
        return "\n".join(lines + ["No students available. Add records to display statistics."])
    width = max(20, *(len(student.name) for student in records))
    lines += [f"{'Student':<{width}} | {'Score':>6}", "-" * (width + 9)]
    lines += [f"{student.name:<{width}} | {student.score:>6.2f}" for student in records]
    summary = score_summary(records)
    lines += ["-" * (width + 9), f"Student count: {summary['count']}"]
    for label in ("highest", "lowest", "average", "median"):
        lines.append(f"{label.title() + ' score:':<16} {summary[label]:.2f}")
    return "\n".join(lines)


def main() -> None:
    """Print the default demonstration; safe when STUDENTS is empty."""
    print(format_report(STUDENTS))


if __name__ == "__main__":
    main()
