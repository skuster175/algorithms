"""Tests for BFS Shortest Path."""
from solution import bfs_shortest_path, bfs_distance


GRAPH = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"],
}


def test_direct_neighbor():
    path = bfs_shortest_path(GRAPH, "A", "B")
    assert path == ["A", "B"]


def test_two_hops():
    path = bfs_shortest_path(GRAPH, "A", "D")
    assert path == ["A", "B", "D"]


def test_same_node():
    assert bfs_shortest_path(GRAPH, "A", "A") == ["A"]


def test_no_path():
    graph = {"A": ["B"], "B": ["A"], "C": []}
    assert bfs_shortest_path(graph, "A", "C") is None


def test_distance():
    assert bfs_distance(GRAPH, "A", "F") == 2


def test_distance_unreachable():
    graph = {"A": [], "B": []}
    assert bfs_distance(graph, "A", "B") == -1


def test_shortest_of_multiple():
    path = bfs_shortest_path(GRAPH, "A", "F")
    assert len(path) == 3  # A->C->F
