"""Run the student score demonstration."""

from students import STUDENTS
from utils.helpers import average_score, highest_score, lowest_score


def main():
    print("Student Score Manager | v1.0")
    if not STUDENTS:
        print("No students available. Add records to display statistics.")
        return
    for student in STUDENTS:
        print(f"{student['name']:<16} {student['score']:>3}")
    print(f"Highest score: {highest_score(STUDENTS)}")
    print(f"Lowest score:  {lowest_score(STUDENTS)}")
    print(f"Average score: {average_score(STUDENTS):.2f}")


if __name__ == "__main__":
    main()
