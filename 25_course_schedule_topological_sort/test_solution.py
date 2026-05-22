"""Tests for Course Schedule — Topological Sort."""
from solution import can_finish, topological_sort


def test_no_prereqs():
    assert can_finish(3, []) is True


def test_simple_chain():
    order = topological_sort(3, [(1, 0), (2, 1)])
    assert order == [0, 1, 2]


def test_cycle():
    assert can_finish(2, [(0, 1), (1, 0)]) is False


def test_complex_valid():
    prereqs = [(1, 0), (2, 0), (3, 1), (3, 2)]
    order = topological_sort(4, prereqs)
    assert order is not None
    assert len(order) == 4
    assert order.index(0) < order.index(1)
    assert order.index(0) < order.index(2)


def test_single_course():
    assert can_finish(1, []) is True


def test_self_loop():
    assert can_finish(1, [(0, 0)]) is False


def test_multiple_components():
    prereqs = [(1, 0), (3, 2)]
    order = topological_sort(4, prereqs)
    assert order is not None
    assert order.index(0) < order.index(1)
    assert order.index(2) < order.index(3)
