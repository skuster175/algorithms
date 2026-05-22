"""Container With Most Water — Two Pointer approach."""


def max_area(heights: list[int]) -> int:
    """Find two lines forming the container with most water.

    Args:
        heights: List of non-negative integers representing heights.

    Returns:
        Maximum water area.
    """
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
