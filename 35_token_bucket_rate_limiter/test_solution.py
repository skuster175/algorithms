"""Tests for Token Bucket Rate Limiter."""
import pytest
from solution import TokenBucket


def test_initial_burst():
    tb = TokenBucket(capacity=5, refill_rate=1.0)
    for _ in range(5):
        assert tb.allow(0.0) is True
    assert tb.allow(0.0) is False


def test_refill():
    tb = TokenBucket(capacity=5, refill_rate=1.0)
    for _ in range(5):
        tb.allow(0.0)
    assert tb.allow(0.0) is False
    assert tb.allow(3.0) is True  # 3 seconds = 3 new tokens


def test_capacity_cap():
    tb = TokenBucket(capacity=5, refill_rate=10.0)
    tb.allow(0.0)  # use 1 token (4 remain)
    # After 100 seconds, should have capacity (5), not 1004
    assert tb.allow(100.0) is True
    assert tb.tokens <= 5.0


def test_steady_rate():
    tb = TokenBucket(capacity=1, refill_rate=1.0)
    tb.allow(0.0)  # exhaust
    assert tb.allow(0.5) is False  # only 0.5 token
    assert tb.allow(1.0) is True   # 0.5 + 0.5 = 1.0


def test_multiple_tokens():
    tb = TokenBucket(capacity=10, refill_rate=1.0)
    assert tb.allow(0.0, tokens_needed=5) is True
    assert tb.allow(0.0, tokens_needed=5) is True
    assert tb.allow(0.0, tokens_needed=1) is False


def test_fractional_refill():
    tb = TokenBucket(capacity=10, refill_rate=2.0)
    for _ in range(10):
        tb.allow(0.0)
    assert tb.allow(0.5) is True  # 0.5s * 2/s = 1 token
