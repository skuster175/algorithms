"""Sliding Window Maximum using monotonic deque."""
from collections import deque


def max_sliding_window(nums: list[int], k: int) -> list[int]:
    """Return the maximum in each sliding window of size k.

    Args:
        nums: Input array.
        k: Window size.

    Returns:
        List of window maximums.
    """
    if not nums or k <= 0:
        return []
    if k == 1:
        return list(nums)
    if k >= len(nums):
        return [max(nums)]

    dq: deque[int] = deque()  # indices
    result: list[int] = []

    for i in range(len(nums)):
        while dq and dq[0] <= i - k:
            dq.popleft()
        while dq and nums[dq[-1]] <= nums[i]:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(nums[dq[0]])

    return result
