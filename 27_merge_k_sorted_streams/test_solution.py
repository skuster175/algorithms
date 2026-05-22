"""Tests for Merge K Sorted Streams."""
from solution import merge_k_sorted, merge_k_sorted_iter


def test_basic():
    streams = [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
    assert merge_k_sorted(streams) == list(range(1, 10))


def test_different_lengths():
    streams = [[1, 2], [3], [4, 5, 6, 7]]
    assert merge_k_sorted(streams) == [1, 2, 3, 4, 5, 6, 7]


def test_single_stream():
    assert merge_k_sorted([[1, 2, 3]]) == [1, 2, 3]


def test_empty_streams():
    assert merge_k_sorted([[], [], []]) == []


def test_mixed_empty():
    assert merge_k_sorted([[], [1, 3], [], [2]]) == [1, 2, 3]


def test_duplicates():
    streams = [[1, 1, 2], [1, 2, 3]]
    assert merge_k_sorted(streams) == [1, 1, 1, 2, 2, 3]


def test_negative():
    streams = [[-5, -1, 3], [-3, 0, 2]]
    assert merge_k_sorted(streams) == [-5, -3, -1, 0, 2, 3]


def test_iterator_version():
    streams = [[1, 3], [2, 4]]
    assert list(merge_k_sorted_iter(streams)) == [1, 2, 3, 4]
