import pytest

from gradebook.stats import average


def test_average_of_two_scores():
    assert average([80, 90]) == 85


def test_average_of_one_score():
    assert average([100]) == 100


def test_average_of_many_scores():
    assert average([60, 70, 80, 90]) == 75


def test_average_of_empty_list_raises():
    with pytest.raises(ValueError):
        average([])
