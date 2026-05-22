"""Two Sum — find indices of two numbers that add to target."""


def two_sum(nums: list[int], target: int) -> list[int]:
    """Return indices of two numbers that sum to target.

    Args:
        nums: List of integers.
        target: Target sum.

    Returns:
        List of two indices [i, j] where nums[i] + nums[j] == target.
    """
    seen: dict[int, int] = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []
