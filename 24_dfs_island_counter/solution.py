"""DFS Island Counter."""


def count_islands(grid: list[list[str]]) -> int:
    """Count the number of islands in a 2D grid.

    Args:
        grid: 2D grid of '1' (land) and '0' (water). Modified in place.

    Returns:
        Number of islands.
    """
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r: int, c: int) -> None:
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != "1":
            return
        grid[r][c] = "0"
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                dfs(r, c)
                count += 1

    return count


def count_islands_safe(grid: list[list[str]]) -> int:
    """Count islands without modifying the original grid."""
    if not grid or not grid[0]:
        return 0
    copy = [row[:] for row in grid]
    return count_islands(copy)
