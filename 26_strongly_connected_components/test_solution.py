"""Tests for Strongly Connected Components."""
from solution import tarjan_scc


def test_single_scc():
    graph = {"A": ["B"], "B": ["C"], "C": ["A"]}
    sccs = tarjan_scc(graph)
    assert len(sccs) == 1
    assert set(sccs[0]) == {"A", "B", "C"}


def test_no_edges():
    graph = {"A": [], "B": [], "C": []}
    sccs = tarjan_scc(graph)
    assert len(sccs) == 3


def test_two_sccs():
    graph = {
        "A": ["B"],
        "B": ["A", "C"],
        "C": ["D"],
        "D": ["C"],
    }
    sccs = tarjan_scc(graph)
    assert len(sccs) == 2
    scc_sets = [set(s) for s in sccs]
    assert {"A", "B"} in scc_sets
    assert {"C", "D"} in scc_sets


def test_dag():
    graph = {"A": ["B"], "B": ["C"], "C": []}
    sccs = tarjan_scc(graph)
    assert len(sccs) == 3


def test_self_loop():
    graph = {"A": ["A"]}
    sccs = tarjan_scc(graph)
    assert len(sccs) == 1
    assert sccs[0] == ["A"]


def test_complex():
    graph = {
        "1": ["2"],
        "2": ["3"],
        "3": ["1", "4"],
        "4": ["5"],
        "5": ["6"],
        "6": ["4"],
    }
    sccs = tarjan_scc(graph)
    assert len(sccs) == 2
