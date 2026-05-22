"""Tests for DFS Island Counter."""
from solution import count_islands_safe


def test_single_island():
    grid = [
        ["1", "1", "0"],
        ["1", "1", "0"],
        ["0", "0", "0"],
    ]
    assert count_islands_safe(grid) == 1


def test_multiple_islands():
    grid = [
        ["1", "0", "1"],
        ["0", "0", "0"],
        ["1", "0", "1"],
    ]
    assert count_islands_safe(grid) == 4


def test_connected():
    grid = [
        ["1", "1", "1"],
        ["1", "1", "1"],
    ]
    assert count_islands_safe(grid) == 1


def test_no_land():
    grid = [["0", "0"], ["0", "0"]]
    assert count_islands_safe(grid) == 0


def test_all_land():
    grid = [["1", "1"], ["1", "1"]]
    assert count_islands_safe(grid) == 1


def test_empty():
    assert count_islands_safe([]) == 0


def test_single_cell():
    assert count_islands_safe([["1"]]) == 1
    assert count_islands_safe([["0"]]) == 0


def test_l_shaped():
    grid = [
        ["1", "0", "0"],
        ["1", "0", "0"],
        ["1", "1", "1"],
    ]
    assert count_islands_safe(grid) == 1
