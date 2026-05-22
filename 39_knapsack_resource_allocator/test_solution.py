"""Tests for Knapsack Resource Allocator."""
from solution import Item, knapsack, knapsack_value_only


def test_basic():
    items = [
        Item("A", 2, 3),
        Item("B", 3, 4),
        Item("C", 4, 5),
        Item("D", 5, 6),
    ]
    value, selected = knapsack(items, 5)
    assert value == 7  # A + B
    names = {s.name for s in selected}
    assert names == {"A", "B"}


def test_exact_fit():
    items = [Item("X", 5, 10)]
    value, selected = knapsack(items, 5)
    assert value == 10
    assert len(selected) == 1


def test_too_heavy():
    items = [Item("X", 10, 100)]
    value, selected = knapsack(items, 5)
    assert value == 0
    assert selected == []


def test_empty_items():
    value, selected = knapsack([], 10)
    assert value == 0
    assert selected == []


def test_zero_capacity():
    items = [Item("A", 1, 1)]
    value, selected = knapsack(items, 0)
    assert value == 0


def test_classic_example():
    items = [
        Item("item1", 1, 1),
        Item("item2", 3, 4),
        Item("item3", 4, 5),
        Item("item4", 5, 7),
    ]
    value, _ = knapsack(items, 7)
    assert value == 9  # item2 + item3


def test_space_optimized():
    items = [Item("A", 2, 3), Item("B", 3, 4), Item("C", 4, 5)]
    assert knapsack_value_only(items, 5) == 7


def test_all_items_fit():
    items = [Item("A", 1, 10), Item("B", 1, 20), Item("C", 1, 30)]
    value, selected = knapsack(items, 10)
    assert value == 60
    assert len(selected) == 3
