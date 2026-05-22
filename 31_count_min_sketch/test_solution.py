"""Tests for Count-Min Sketch."""
from solution import CountMinSketch


def test_single_item():
    cms = CountMinSketch(width=100, depth=3)
    cms.add("apple", 5)
    assert cms.estimate("apple") >= 5


def test_estimate_never_undercount():
    cms = CountMinSketch(width=1000, depth=5)
    cms.add("a", 10)
    cms.add("b", 20)
    cms.add("c", 5)
    assert cms.estimate("a") >= 10
    assert cms.estimate("b") >= 20
    assert cms.estimate("c") >= 5


def test_unknown_item():
    cms = CountMinSketch(width=100, depth=3)
    cms.add("known")
    est = cms.estimate("unknown")
    assert est >= 0


def test_total_count():
    cms = CountMinSketch()
    cms.add("a", 5)
    cms.add("b", 3)
    assert cms.total == 8


def test_accuracy_with_many_items():
    cms = CountMinSketch(width=2000, depth=7)
    for i in range(1000):
        cms.add(f"item_{i}")
    cms.add("target", 100)
    est = cms.estimate("target")
    assert 100 <= est <= 110  # small over-count acceptable


def test_optimal_params():
    w, d = CountMinSketch.optimal_params(epsilon=0.01, delta=0.001)
    assert w > 200
    assert d >= 7
