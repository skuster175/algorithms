"""Tests for Alert Rate Limiter."""
from solution import RateLimiter


def test_basic_allow():
    rl = RateLimiter(max_alerts=3, window_size=10.0)
    assert rl.allow("alice", 1.0) is True
    assert rl.allow("alice", 2.0) is True
    assert rl.allow("alice", 3.0) is True
    assert rl.allow("alice", 4.0) is False


def test_window_expiry():
    rl = RateLimiter(max_alerts=2, window_size=5.0)
    assert rl.allow("bob", 1.0) is True
    assert rl.allow("bob", 2.0) is True
    assert rl.allow("bob", 3.0) is False
    assert rl.allow("bob", 7.0) is True  # timestamp 1.0 expired


def test_independent_users():
    rl = RateLimiter(max_alerts=1, window_size=10.0)
    assert rl.allow("alice", 1.0) is True
    assert rl.allow("bob", 1.0) is True
    assert rl.allow("alice", 2.0) is False
    assert rl.allow("bob", 2.0) is False


def test_exact_boundary():
    rl = RateLimiter(max_alerts=1, window_size=5.0)
    assert rl.allow("user", 0.0) is True
    assert rl.allow("user", 5.0) is True  # exactly at boundary, old one expires


def test_many_users():
    rl = RateLimiter(max_alerts=2, window_size=10.0)
    for i in range(100):
        assert rl.allow(f"user_{i}", 1.0) is True
    for i in range(100):
        assert rl.allow(f"user_{i}", 2.0) is True
    for i in range(100):
        assert rl.allow(f"user_{i}", 3.0) is False
