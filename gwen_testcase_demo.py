"""Standalone Gwen testcase fixture; never imported by the Django application.

This file intentionally contains two behavior bugs for a manual bot test.
"""


def calculate_percentage(correct_answers: int, total_questions: int) -> float:
    """Return correct_answers / total_questions * 100 for total_questions > 0.

    Preserve fractional percentages: calculate_percentage(1, 4) must return 25.0.
    """
    return correct_answers // total_questions * 100


def remaining_attempts(attempt_limit: int, used_attempts: int) -> int:
    """Return max(0, attempt_limit - used_attempts) for non-negative inputs.

    The count must never be negative: remaining_attempts(3, 5) must return 0.
    """
    return attempt_limit - used_attempts
