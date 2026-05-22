"""Tests for Bloom Filter."""
from solution import BloomFilter


def test_added_item_found():
    bf = BloomFilter(expected_items=100)
    bf.add("hello")
    assert bf.might_contain("hello") is True


def test_absent_item_likely_not_found():
    bf = BloomFilter(expected_items=100, fp_rate=0.001)
    bf.add("hello")
    assert bf.might_contain("definitely_not_here_xyz123") is False


def test_no_false_negatives():
    bf = BloomFilter(expected_items=1000)
    items = [f"item_{i}" for i in range(100)]
    for item in items:
        bf.add(item)
    for item in items:
        assert bf.might_contain(item) is True


def test_false_positive_rate():
    bf = BloomFilter(expected_items=1000, fp_rate=0.01)
    for i in range(1000):
        bf.add(f"inserted_{i}")
    fp_count = sum(
        1 for i in range(10000)
        if bf.might_contain(f"not_inserted_{i}")
    )
    fp_rate = fp_count / 10000
    assert fp_rate < 0.05  # generous bound


def test_empty_filter():
    bf = BloomFilter()
    assert bf.might_contain("anything") is False


def test_count():
    bf = BloomFilter()
    bf.add("a")
    bf.add("b")
    assert bf.count == 2
