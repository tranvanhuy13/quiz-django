"""Baseline cases only; Gwen should propose tests for the missing edge cases."""

import unittest

from gwen_testcase_demo import calculate_percentage, remaining_attempts


class DemoBaselineTests(unittest.TestCase):
    def test_all_answers_correct(self):
        self.assertEqual(calculate_percentage(4, 4), 100.0)

    def test_attempts_still_available(self):
        self.assertEqual(remaining_attempts(3, 1), 2)


if __name__ == "__main__":
    unittest.main()
