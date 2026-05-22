"""Tests for Top K Frequent Elements."""
import pytest
from solution import top_k_frequent_heap, top_k_frequent_bucket


@pytest.mark.parametrize("func", [top_k_frequent_heap, top_k_frequent_bucket])
def test_basic(func):
    result = func([1, 1, 1, 2, 2, 3], 2)
    assert set(result) == {1, 2}


@pytest.mark.parametrize("func", [top_k_frequent_heap, top_k_frequent_bucket])
def test_single_element(func):
    assert func([1], 1) == [1]


@pytest.mark.parametrize("func", [top_k_frequent_heap, top_k_frequent_bucket])
def test_all_same(func):
    assert func([5, 5, 5], 1) == [5]


@pytest.mark.parametrize("func", [top_k_frequent_heap, top_k_frequent_bucket])
def test_k_equals_unique(func):
    result = func([1, 2, 3], 3)
    assert set(result) == {1, 2, 3}


@pytest.mark.parametrize("func", [top_k_frequent_heap, top_k_frequent_bucket])
def test_negative_numbers(func):
    result = func([-1, -1, -2, -2, -2, -3], 1)
    assert result == [-2]
