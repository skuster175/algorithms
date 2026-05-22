"""Tests for Sliding Window Maximum."""
from solution import max_sliding_window


def test_basic():
    assert max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]


def test_window_one():
    assert max_sliding_window([1, 2, 3], 1) == [1, 2, 3]


def test_window_equals_length():
    assert max_sliding_window([1, 2, 3], 3) == [3]


def test_decreasing():
    assert max_sliding_window([5, 4, 3, 2, 1], 2) == [5, 4, 3, 2]


def test_increasing():
    assert max_sliding_window([1, 2, 3, 4, 5], 2) == [2, 3, 4, 5]


def test_all_same():
    assert max_sliding_window([3, 3, 3, 3], 2) == [3, 3, 3]


def test_empty():
    assert max_sliding_window([], 3) == []


def test_negative():
    assert max_sliding_window([-1, -3, -2, -5], 2) == [-1, -2, -2]
