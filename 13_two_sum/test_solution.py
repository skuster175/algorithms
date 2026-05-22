"""Tests for Two Sum."""
from solution import two_sum


def test_basic():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]


def test_middle_elements():
    assert two_sum([3, 2, 4], 6) == [1, 2]


def test_negative_numbers():
    result = two_sum([-1, -2, -3, -4, -5], -8)
    assert result == [2, 4]


def test_zeros():
    assert two_sum([0, 4, 3, 0], 0) == [0, 3]


def test_large_numbers():
    assert two_sum([1000000, 500000, 500000], 1000000) == [1, 2]


def test_no_solution():
    assert two_sum([1, 2, 3], 100) == []
