# DFS Island Counter

**Difficulty:** Medium

## Description
Given a 2D grid of `'1'` (land) and `'0'` (water), count the number of islands. An island is surrounded by water and formed by connecting adjacent lands horizontally or vertically.

## Purpose
Classic graph/grid traversal problem using DFS. Tests **flood fill**, **visited tracking**, and **implicit graph** representation. This pattern applies to image processing, connected component analysis, and cluster detection.

## Pseudocode
```
function count_islands(grid):
    count = 0
    for each cell (r, c) in grid:
        if grid[r][c] == '1':
            dfs_mark(grid, r, c)  # flood fill
            count += 1
    return count

function dfs_mark(grid, r, c):
    if out of bounds or grid[r][c] != '1': return
    grid[r][c] = '0'  # mark visited
    dfs_mark(grid, r+1, c)
    dfs_mark(grid, r-1, c)
    dfs_mark(grid, r, c+1)
    dfs_mark(grid, r, c-1)
```

## Complexity
- **Time:** O(R × C)
- **Space:** O(R × C) worst case for recursion stack

## Key Concepts
- DFS flood fill
- Implicit graph on 2D grid
- In-place visited marking
