"""Tests for Transaction Sum Window."""
import pytest
from solution import moving_average


def test_basic_window():
    assert moving_average([1, 2, 3, 4, 5], 3) == pytest.approx([2.0, 3.0, 4.0])


def test_window_size_one():
    assert moving_average([10, 20, 30], 1) == pytest.approx([10.0, 20.0, 30.0])


def test_window_equals_length():
    assert moving_average([1, 2, 3], 3) == pytest.approx([2.0])


def test_empty_input():
    assert moving_average([], 3) == []


def test_window_larger_than_input():
    assert moving_average([1, 2], 5) == []


def test_negative_values():
    assert moving_average([-1, -2, -3, -4], 2) == pytest.approx([-1.5, -2.5, -3.5])


def test_mixed_values():
    assert moving_average([100, 0, 50, 0, 100], 2) == pytest.approx([50.0, 25.0, 25.0, 50.0])


def test_invalid_k():
    with pytest.raises(ValueError):
        moving_average([1, 2, 3], 0)


def test_single_element():
    assert moving_average([42], 1) == pytest.approx([42.0])
