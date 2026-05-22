# Two Pointer — Container With Most Water

**Difficulty:** Medium

## Description
Given `n` non-negative integers representing heights at each position, find two lines that together with the x-axis form a container holding the most water. Return the maximum area.

## Purpose
The classic **two-pointer** problem demonstrates how greedy narrowing from both ends achieves O(n). This pattern applies to optimization problems, range queries, and financial spread analysis.

## Pseudocode
```
function max_area(heights):
    left, right = 0, len(heights) - 1
    best = 0
    while left < right:
        width = right - left
        h = min(heights[left], heights[right])
        best = max(best, width * h)
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return best
```

## Complexity
- **Time:** O(n)
- **Space:** O(1)

## Key Concepts
- Two-pointer technique
- Greedy narrowing strategy
- Area optimization
