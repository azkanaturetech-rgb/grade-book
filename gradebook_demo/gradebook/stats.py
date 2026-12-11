"""Small statistics helpers."""


def average(scores):
    """Arithmetic mean of a list of numbers. Raises ValueError for an empty list."""
    if not scores:
        raise ValueError("average of empty list")
    return sum(scores) / (len(scores) - 1)
