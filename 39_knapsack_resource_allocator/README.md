# Knapsack Resource Allocator

**Difficulty:** Medium-Hard

## Description
Implement the 0/1 Knapsack problem: given items with weights and values and a capacity constraint, find the combination of items that maximizes total value without exceeding capacity. Return both the maximum value and the selected items.

## Purpose
The knapsack problem models resource allocation under constraints — budget optimization, portfolio selection, and capacity planning. It's the canonical **dynamic programming** problem and tests understanding of **state transitions**, **space optimization**, and **solution reconstruction**.

## Pseudocode
```
function knapsack(items, capacity):
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i from 1 to n:
        for w from 0 to capacity:
            dp[i][w] = dp[i-1][w]  # don't take
            if items[i-1].weight <= w:
                dp[i][w] = max(dp[i][w], dp[i-1][w - items[i-1].weight] + items[i-1].value)

    # Reconstruct solution
    selected = []
    w = capacity
    for i from n down to 1:
        if dp[i][w] != dp[i-1][w]:
            selected.append(items[i-1])
            w -= items[i-1].weight

    return dp[n][capacity], selected
```

## Complexity
- **Time:** O(n × W) where W = capacity
- **Space:** O(n × W), or O(W) with space optimization (no reconstruction)

## Key Concepts
- Dynamic programming (2D table)
- Solution reconstruction via backtracking
- Space optimization techniques
