# Max Subarray (Kadane's Algorithm)

**Difficulty:** Easy-Medium

## Description
Given an integer array `nums`, find the contiguous subarray with the largest sum and return that sum. Also return the start and end indices of the subarray.

## Purpose
Kadane's algorithm is a classic dynamic programming optimization. It demonstrates how to convert an O(n²) problem to O(n) using a running maximum. This pattern applies to profit/loss maximization, peak detection, and signal processing.

## Pseudocode
```
function max_subarray(nums):
    max_sum = current_sum = nums[0]
    start = end = temp_start = 0
    for i from 1 to len(nums) - 1:
        if current_sum + nums[i] < nums[i]:
            current_sum = nums[i]
            temp_start = i
        else:
            current_sum += nums[i]
        if current_sum > max_sum:
            max_sum = current_sum
            start = temp_start
            end = i
    return max_sum, start, end
```

## Complexity
- **Time:** O(n)
- **Space:** O(1)

## Key Concepts
- Dynamic programming (space-optimized)
- Running maximum maintenance
- Subarray tracking
