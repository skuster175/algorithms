"""Knapsack Resource Allocator — 0/1 Knapsack with reconstruction."""
from dataclasses import dataclass


@dataclass
class Item:
    name: str
    weight: int
    value: int


def knapsack(items: list[Item], capacity: int) -> tuple[int, list[Item]]:
    """Solve the 0/1 knapsack problem.

    Args:
        items: List of items with name, weight, and value.
        capacity: Maximum weight capacity.

    Returns:
        Tuple of (maximum_value, list_of_selected_items).
    """
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if items[i - 1].weight <= w:
                val = dp[i - 1][w - items[i - 1].weight] + items[i - 1].value
                dp[i][w] = max(dp[i][w], val)

    # Reconstruct
    selected: list[Item] = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(items[i - 1])
            w -= items[i - 1].weight

    selected.reverse()
    return dp[n][capacity], selected


def knapsack_value_only(items: list[Item], capacity: int) -> int:
    """Space-optimized version returning only the maximum value.

    Uses O(W) space instead of O(n*W).
    """
    dp = [0] * (capacity + 1)
    for item in items:
        for w in range(capacity, item.weight - 1, -1):
            dp[w] = max(dp[w], dp[w - item.weight] + item.value)
    return dp[capacity]
