"""Calculate score statistics without changing the supplied records."""


def _scores(students):
    scores = [student["score"] for student in students]
    if not scores:
        raise ValueError("At least one student is required")
    if any(isinstance(score, bool) or not isinstance(score, (int, float))
           or not 0 <= score <= 100 for score in scores):
        raise ValueError("Scores must be numbers between 0 and 100")
    return scores


def highest_score(students):
    return max(_scores(students))


def lowest_score(students):
    return min(_scores(students))


def average_score(students):
    scores = _scores(students)
    return sum(scores) / len(scores)


def median_score(students):
    """Find the middle score with Python's statistics module."""
    from statistics import median

    return median(_scores(students))
