import pytest

from gradebook.book import Gradebook


def make_book():
    book = Gradebook()
    book.add_score("ana", 90)
    book.add_score("ana", 100)
    book.add_score("ben", 70)
    book.add_score("ben", 80)
    book.add_score("ben", 90)
    book.add_score("cy", 60)
    return book


def test_student_average():
    book = make_book()
    assert book.student_average("ana") == 95
    assert book.student_average("ben") == 80
    assert book.student_average("cy") == 60


def test_unknown_student_raises():
    with pytest.raises(KeyError):
        make_book().student_average("zed")


def test_add_score_validates_input():
    book = Gradebook()
    with pytest.raises(ValueError):
        book.add_score("ana", 101)
    with pytest.raises(ValueError):
        book.add_score("ana", 50, weight=0)


def test_weighted_average():
    book = Gradebook()
    book.add_score("dee", 100, weight=3)
    book.add_score("dee", 70, weight=1)
    assert book.weighted_average("dee") == 92.5


def test_weighted_average_with_equal_weights_matches_plain_average():
    book = make_book()
    assert book.weighted_average("ben") == 80


def test_top_students_best_first():
    assert make_book().top_students(2) == ["ana", "ben"]


def test_top_students_default_returns_all_three_here():
    assert make_book().top_students() == ["ana", "ben", "cy"]


def test_class_average_is_average_of_student_averages():
    assert round(make_book().class_average(), 2) == 78.33


def test_class_average_with_no_students_raises():
    with pytest.raises(ValueError):
        Gradebook().class_average()
