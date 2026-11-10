"""Regression tests for empty console input."""
import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch
import app

class ApplicationTests(unittest.TestCase):
    def test_empty_students_is_friendly(self):
        output = io.StringIO()
        with patch.object(app, "STUDENTS", []), redirect_stdout(output):
            app.main()
        self.assertIn("No students available", output.getvalue())
        self.assertNotIn("Highest", output.getvalue())
