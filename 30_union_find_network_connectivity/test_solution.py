"""Tests for Union-Find."""
from solution import UnionFind, count_components_after_edges


def test_basic_union():
    uf = UnionFind(5)
    assert uf.connected(0, 1) is False
    uf.union(0, 1)
    assert uf.connected(0, 1) is True


def test_transitive():
    uf = UnionFind(5)
    uf.union(0, 1)
    uf.union(1, 2)
    assert uf.connected(0, 2) is True


def test_separate_components():
    uf = UnionFind(4)
    uf.union(0, 1)
    uf.union(2, 3)
    assert uf.connected(0, 1) is True
    assert uf.connected(2, 3) is True
    assert uf.connected(0, 2) is False


def test_duplicate_union():
    uf = UnionFind(3)
    assert uf.union(0, 1) is True
    assert uf.union(0, 1) is False


def test_component_count():
    uf = UnionFind(4)
    assert uf.components == 4
    uf.union(0, 1)
    assert uf.components == 3
    uf.union(2, 3)
    assert uf.components == 2
    uf.union(0, 2)
    assert uf.components == 1


def test_count_components_after_edges():
    result = count_components_after_edges(5, [(0, 1), (1, 2), (3, 4), (0, 4)])
    assert result == [4, 3, 2, 1]


def test_single_node():
    uf = UnionFind(1)
    assert uf.components == 1
    assert uf.find(0) == 0
