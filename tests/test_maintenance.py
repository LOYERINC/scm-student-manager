"""Regression coverage for validation, fresh data and added statistics."""
import unittest
from dataclasses import FrozenInstanceError

from app import format_report
from students import Student, load_students, sample_students
from utils.helpers import median_score, score_summary


class MaintenanceTests(unittest.TestCase):
    def test_validation_and_name_normalization(self):
        self.assertEqual(Student("  Ada  ", 90).name, "Ada")
        for name in ("", "  ", None, 123):
            with self.subTest(name=name), self.assertRaises(ValueError):
                Student(name, 80)
        for score in (-1, 101, True, "85", float("nan"), float("inf"), 10**500):
            with self.subTest(score=score), self.assertRaises(ValueError):
                Student("Ada", score)

    def test_loading_empty_and_invalid_records(self):
        self.assertEqual(load_students([]), [])
        for record in ({"name": "Ada"}, {"score": 80}, None, {"name": "Ada", "score": -1}):
            with self.subTest(record=record), self.assertRaisesRegex(ValueError, "record 1"):
                load_students([record])

    def test_fresh_lists_and_immutable_students(self):
        first, second = sample_students(), sample_students()
        first.pop()
        self.assertEqual(len(second), 5)
        with self.assertRaises(FrozenInstanceError):
            second[0].score = 0

    def test_median_odd_even_and_single(self):
        for scores, expected in (([85, 72, 94, 68, 81], 81), ([0, 100], 50), ([42], 42)):
            with self.subTest(scores=scores):
                self.assertEqual(median_score([{"score": n} for n in scores]), expected)
        with self.assertRaises(ValueError):
            median_score([])

    def test_summary_empty_and_generator(self):
        self.assertEqual(score_summary([]), dict(count=0, highest=None, lowest=None, average=None, median=None))
        result = score_summary(Student("Ada", n) for n in [0, 100])
        self.assertEqual(result, dict(count=2, highest=100, lowest=0, average=50, median=50))

    def test_console_formatting_and_input_unchanged(self):
        students = sample_students()
        text = format_report(students)
        self.assertIn("Median score:    81.00", text)
        self.assertEqual(len(students), 5)
        self.assertIn("No students available", format_report([]))
        self.assertIn("A very long student name", format_report([Student("A very long student name", 100)]))
