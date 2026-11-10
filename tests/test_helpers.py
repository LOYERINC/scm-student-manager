import unittest

from students import STUDENTS
from utils.helpers import average_score, highest_score, lowest_score


class ScoreTests(unittest.TestCase):
    def test_demo_statistics(self):
        self.assertEqual(highest_score(STUDENTS), 94)
        self.assertEqual(lowest_score(STUDENTS), 68)
        self.assertEqual(average_score(STUDENTS), 80)

    def test_empty_records(self):
        for helper in (highest_score, lowest_score, average_score):
            with self.subTest(helper=helper.__name__), self.assertRaises(ValueError):
                helper([])

    def test_invalid_scores(self):
        for score in (-1, 101, "85", True, float("nan")):
            with self.subTest(score=score), self.assertRaises(ValueError):
                highest_score([{"name": "Test", "score": score}])

    def test_boundaries_and_ties(self):
        records = [{"score": 0}, {"score": 100}, {"score": 100}]
        self.assertEqual(highest_score(records), 100)
        self.assertEqual(lowest_score(records), 0)
        self.assertAlmostEqual(average_score(records), 200 / 3)


if __name__ == "__main__":
    unittest.main()
