"""Manual reviewer fixture only; not imported by the Django application."""


def apply_discount(price, discount_percent):
    """Apply a 0-100 percentage: price=100 and discount_percent=20 should return 80."""
    return price * (1 - discount_percent / 100)


def has_passed_quiz(score, pass_mark=50):
    """A score equal to or greater than the pass mark must pass the quiz."""
    return score >= pass_mark
