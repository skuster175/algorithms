# Binary Search

**Difficulty:** Easy

## Description
Implement binary search on a sorted array. Return the index of the target element, or -1 if not found. Also implement `lower_bound` (first position where target could be inserted) and `upper_bound` (last position).

## Purpose
Binary search is the foundation of efficient searching and a building block for more complex algorithms. Understanding off-by-one errors and boundary conditions is critical. This directly applies to searching sorted ledgers, time-series data, and partition ranges.

## Pseudocode
```
function binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
```

## Complexity
- **Time:** O(log n)
- **Space:** O(1)

## Key Concepts
- Divide and conquer
- Loop invariant maintenance
- Off-by-one error prevention
- Overflow-safe midpoint calculation
