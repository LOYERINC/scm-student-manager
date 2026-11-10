"""Store student data and show student scores."""

from math import isfinite

from utils.helpers import average_score, highest_score, lowest_score, median_score

STUDENTS = [
    {"name": "Amina Yusuf", "score": 85},
    {"name": "David Okafor", "score": 72},
    {"name": "Grace Bello", "score": 94},
    {"name": "Musa Ibrahim", "score": 68},
    {"name": "Tola Adeyemi", "score": 81},
]


def validate_students(students):
    """Check that each student has a name and a score from 0 to 100."""
    for student in students:
        name = student.get("name")
        score = student.get("score")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Each student must have a name.")
        if isinstance(score, bool) or not isinstance(score, (int, float)):
            raise ValueError("Each score must be a number from 0 to 100.")
        # The range check comes first so very large values are also safe.
        if not 0 <= score <= 100 or not isfinite(score):
            raise ValueError("Each score must be a number from 0 to 100.")


def show_students(students):
    """Show a score table, or a short note if the list is empty."""
    print("Student Score Manager | v1.1")
    if not students:
        print("No students found.")
        return

    validate_students(students)
    print(f"{'Name':<20} {'Score':>6}")
    print("-" * 27)
    for student in students:
        print(f"{student['name']:<20} {student['score']:>6.2f}")
    print("-" * 27)
    print(f"Highest score: {highest_score(students):.2f}")
    print(f"Lowest score:  {lowest_score(students):.2f}")
    print(f"Average score: {average_score(students):.2f}")
    print(f"Median score:  {median_score(students):.2f}")
