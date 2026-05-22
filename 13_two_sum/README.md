# Two Sum

**Difficulty:** Easy

## Description
Given an array of integers `nums` and an integer `target`, return the indices of the two numbers that add up to `target`. Assume exactly one solution exists.

## Purpose
The quintessential array + hash map problem. Tests understanding of **hash-based lookups** to turn an O(n²) brute force into O(n). This pattern appears constantly in financial calculations, matching engines, and data validation.

## Pseudocode
```
function two_sum(nums, target):
    seen = {}   # value -> index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []
```

## Complexity
- **Time:** O(n)
- **Space:** O(n)

## Key Concepts
- Hash map for complement lookup
- Single-pass algorithm
- Index tracking
