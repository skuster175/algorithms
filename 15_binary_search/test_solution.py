"""Tests for Binary Search."""
from solution import binary_search, lower_bound, upper_bound


def test_found():
    assert binary_search([1, 3, 5, 7, 9], 5) == 2


def test_not_found():
    assert binary_search([1, 3, 5, 7, 9], 4) == -1


def test_first_element():
    assert binary_search([1, 3, 5], 1) == 0


def test_last_element():
    assert binary_search([1, 3, 5], 5) == 2


def test_empty():
    assert binary_search([], 1) == -1


def test_single_found():
    assert binary_search([42], 42) == 0


def test_single_not_found():
    assert binary_search([42], 7) == -1


def test_lower_bound():
    assert lower_bound([1, 2, 2, 3, 4], 2) == 1


def test_lower_bound_not_present():
    assert lower_bound([1, 3, 5], 2) == 1


def test_upper_bound():
    assert upper_bound([1, 2, 2, 3, 4], 2) == 3


def test_upper_bound_not_present():
    assert upper_bound([1, 3, 5], 2) == 1


def test_lower_upper_count():
    arr = [1, 2, 2, 2, 3, 4]
    count_of_2 = upper_bound(arr, 2) - lower_bound(arr, 2)
    assert count_of_2 == 3
