"""Course Schedule — Topological Sort using Kahn's Algorithm."""
from collections import defaultdict, deque


def can_finish(num_courses: int, prerequisites: list[tuple[int, int]]) -> bool:
    """Determine if all courses can be completed (no cycles).

    Args:
        num_courses: Total number of courses.
        prerequisites: List of (course, prereq) pairs.

    Returns:
        True if all courses can be finished.
    """
    return topological_sort(num_courses, prerequisites) is not None


def topological_sort(
    num_courses: int, prerequisites: list[tuple[int, int]]
) -> list[int] | None:
    """Return a valid course ordering, or None if impossible (cycle exists).

    Args:
        num_courses: Total number of courses (0 to n-1).
        prerequisites: List of (course, prereq) tuples.

    Returns:
        Valid ordering list, or None if a cycle is detected.
    """
    adj: dict[int, list[int]] = defaultdict(list)
    in_degree = [0] * num_courses

    for course, prereq in prerequisites:
        adj[prereq].append(course)
        in_degree[course] += 1

    queue: deque[int] = deque()
    for i in range(num_courses):
        if in_degree[i] == 0:
            queue.append(i)

    order: list[int] = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in adj[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    if len(order) != num_courses:
        return None
    return order
