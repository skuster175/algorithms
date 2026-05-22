"""Max Subarray — Kadane's Algorithm."""


def max_subarray(nums: list[int]) -> tuple[int, int, int]:
    """Find the contiguous subarray with the largest sum.

    Args:
        nums: Non-empty list of integers.

    Returns:
        Tuple of (max_sum, start_index, end_index).

    Raises:
        ValueError: If nums is empty.
    """
    if not nums:
        raise ValueError("Input array must not be empty")

    max_sum = current_sum = nums[0]
    start = end = temp_start = 0

    for i in range(1, len(nums)):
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


def max_subarray_sum(nums: list[int]) -> int:
    """Return just the maximum subarray sum."""
    result, _, _ = max_subarray(nums)
    return result
