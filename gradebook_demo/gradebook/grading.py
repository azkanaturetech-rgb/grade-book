"""Turning numeric scores into letter grades."""


def letter_grade(score):
    """A: 90 and above, B: 80-89, C: 70-79, D: 60-69, F: below 60.

    Raises ValueError if the score is outside 0-100.
    """
    if score < 0 or score > 100:
        raise ValueError("score must be between 0 and 100")
    if score > 90:
        return "A"
    if score > 80:
        return "B"
    if score > 70:
        return "C"
    if score > 60:
        return "D"
    return "F"


def is_passing(score):
    """A score of 60 or more is a pass."""
    return score >= 60
