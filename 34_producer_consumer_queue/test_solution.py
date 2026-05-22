"""Tests for Producer-Consumer Queue."""
import threading
import time
import pytest
from solution import BoundedQueue, QueueClosed


def test_basic_put_get():
    q = BoundedQueue(3)
    q.put("a")
    q.put("b")
    assert q.get() == "a"
    assert q.get() == "b"


def test_fifo_order():
    q = BoundedQueue(10)
    for i in range(5):
        q.put(i)
    for i in range(5):
        assert q.get() == i


def test_blocking_get():
    q = BoundedQueue(1)
    result = []

    def consumer():
        result.append(q.get(timeout=2.0))

    t = threading.Thread(target=consumer)
    t.start()
    time.sleep(0.1)
    q.put("data")
    t.join(timeout=3.0)
    assert result == ["data"]


def test_close_unblocks_consumer():
    q = BoundedQueue(1)

    def consumer():
        with pytest.raises(QueueClosed):
            q.get(timeout=5.0)

    t = threading.Thread(target=consumer)
    t.start()
    time.sleep(0.1)
    q.close()
    t.join(timeout=3.0)
    assert not t.is_alive()


def test_concurrent_producers_consumers():
    q = BoundedQueue(5)
    produced = list(range(100))
    consumed = []
    lock = threading.Lock()

    def producer(items):
        for item in items:
            q.put(item)

    def consumer(count):
        for _ in range(count):
            item = q.get(timeout=5.0)
            with lock:
                consumed.append(item)

    p1 = threading.Thread(target=producer, args=(produced[:50],))
    p2 = threading.Thread(target=producer, args=(produced[50:],))
    c1 = threading.Thread(target=consumer, args=(50,))
    c2 = threading.Thread(target=consumer, args=(50,))

    for t in [p1, p2, c1, c2]:
        t.start()
    for t in [p1, p2, c1, c2]:
        t.join(timeout=10.0)

    assert sorted(consumed) == produced


def test_size():
    q = BoundedQueue(3)
    assert q.size == 0
    q.put(1)
    assert q.size == 1
