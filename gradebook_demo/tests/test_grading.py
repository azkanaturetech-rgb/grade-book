import pytest

from gradebook.grading import is_passing, letter_grade


def test_clear_cases():
    assert letter_grade(95) == "A"
    assert letter_grade(85) == "B"
    assert letter_grade(75) == "C"
    assert letter_grade(65) == "D"
    assert letter_grade(30) == "F"


def test_exact_boundaries_get_the_higher_grade():
    assert letter_grade(90) == "A"
    assert letter_grade(80) == "B"
    assert letter_grade(70) == "C"
    assert letter_grade(60) == "D"


def test_just_below_boundaries():
    assert letter_grade(89.9) == "B"
    assert letter_grade(59.9) == "F"


def test_perfect_and_zero():
    assert letter_grade(100) == "A"
    assert letter_grade(0) == "F"


def test_out_of_range_raises():
    with pytest.raises(ValueError):
        letter_grade(101)
    with pytest.raises(ValueError):
        letter_grade(-1)


def test_is_passing():
    assert is_passing(60) is True
    assert is_passing(59) is False
