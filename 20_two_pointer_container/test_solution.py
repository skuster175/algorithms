"""Tests for Container With Most Water."""
from solution import max_area


def test_basic():
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49


def test_two_elements():
    assert max_area([1, 1]) == 1


def test_decreasing():
    assert max_area([4, 3, 2, 1]) == 4


def test_increasing():
    assert max_area([1, 2, 3, 4]) == 4


def test_uniform():
    assert max_area([5, 5, 5, 5]) == 15


def test_single():
    assert max_area([5]) == 0


def test_empty():
    assert max_area([]) == 0


def test_tall_ends():
    assert max_area([10, 1, 1, 1, 10]) == 40
