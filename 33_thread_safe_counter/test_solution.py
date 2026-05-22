"""Tests for Thread-Safe Counter."""
import threading
from solution import ThreadSafeCounter


def test_basic_operations():
    c = ThreadSafeCounter()
    assert c.get() == 0
    c.increment()
    assert c.get() == 1
    c.decrement()
    assert c.get() == 0


def test_increment_amount():
    c = ThreadSafeCounter()
    c.increment(5)
    assert c.get() == 5


def test_reset():
    c = ThreadSafeCounter(10)
    prev = c.reset()
    assert prev == 10
    assert c.get() == 0


def test_compare_and_set():
    c = ThreadSafeCounter(5)
    assert c.compare_and_set(5, 10) is True
    assert c.get() == 10
    assert c.compare_and_set(5, 20) is False
    assert c.get() == 10


def test_concurrent_increments():
    c = ThreadSafeCounter()
    num_threads = 10
    increments_per_thread = 1000
    threads = []

    def worker():
        for _ in range(increments_per_thread):
            c.increment()

    for _ in range(num_threads):
        t = threading.Thread(target=worker)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    assert c.get() == num_threads * increments_per_thread


def test_concurrent_mixed():
    c = ThreadSafeCounter(5000)
    threads = []

    def inc_worker():
        for _ in range(1000):
            c.increment()

    def dec_worker():
        for _ in range(1000):
            c.decrement()

    for _ in range(5):
        threads.append(threading.Thread(target=inc_worker))
        threads.append(threading.Thread(target=dec_worker))

    for t in threads:
        t.start()
    for t in threads:
        t.join()

    assert c.get() == 5000
