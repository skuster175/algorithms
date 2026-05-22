"""Tests for Stream Top-K with Time Decay."""
import math
import pytest
from solution import StreamTopK


def test_single_insert_query():
    s = StreamTopK(decay_lambda=0.1)
    s.insert("A", 100.0, 0.0)
    result = s.query_top_k(1, 0.0)
    assert len(result) == 1
    assert result[0][0] == "A"
    assert result[0][1] == pytest.approx(100.0)


def test_decay_over_time():
    s = StreamTopK(decay_lambda=0.1)
    s.insert("A", 100.0, 0.0)
    result = s.query_top_k(1, 10.0)
    expected = 100.0 * math.exp(-0.1 * 10.0)
    assert result[0][1] == pytest.approx(expected)


def test_top_k_ordering():
    s = StreamTopK(decay_lambda=0.01)
    s.insert("A", 50.0, 0.0)
    s.insert("B", 100.0, 0.0)
    s.insert("C", 75.0, 0.0)
    result = s.query_top_k(2, 0.0)
    assert result[0][0] == "B"
    assert result[1][0] == "C"


def test_recent_beats_old():
    s = StreamTopK(decay_lambda=1.0)
    s.insert("old", 1000.0, 0.0)
    s.insert("new", 10.0, 10.0)
    result = s.query_top_k(1, 10.0)
    # old decayed: 1000 * e^(-10) ≈ 0.0000454
    # new decayed: 10 * e^0 = 10
    assert result[0][0] == "new"


def test_accumulation():
    s = StreamTopK(decay_lambda=0.1)
    s.insert("A", 50.0, 0.0)
    s.insert("A", 50.0, 1.0)
    result = s.query_top_k(1, 1.0)
    expected = 50.0 * math.exp(-0.1 * 1.0) + 50.0
    assert result[0][1] == pytest.approx(expected)


def test_k_larger_than_entries():
    s = StreamTopK(decay_lambda=0.01)
    s.insert("A", 100.0, 0.0)
    result = s.query_top_k(5, 0.0)
    assert len(result) == 1


def test_empty():
    s = StreamTopK()
    assert s.query_top_k(3, 0.0) == []
