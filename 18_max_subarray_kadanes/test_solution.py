"""Tests for Max Subarray."""
import pytest
from solution import max_subarray, max_subarray_sum


def test_basic():
    total, start, end = max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4])
    assert total == 6
    assert start == 3
    assert end == 6


def test_all_positive():
    total, start, end = max_subarray([1, 2, 3, 4])
    assert total == 10


def test_all_negative():
    total, start, end = max_subarray([-3, -2, -1, -4])
    assert total == -1
    assert start == 2
    assert end == 2


def test_single_element():
    assert max_subarray_sum([42]) == 42


def test_mixed():
    assert max_subarray_sum([5, -3, 5]) == 7


def test_empty_raises():
    with pytest.raises(ValueError):
        max_subarray([])


def test_zeros():
    assert max_subarray_sum([0, 0, 0]) == 0
