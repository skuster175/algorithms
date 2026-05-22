# Thread-Safe Counter

**Difficulty:** Medium

## Description
Implement a thread-safe counter that supports `increment()`, `decrement()`, `get()`, and `reset()`. Demonstrate correctness under concurrent access from multiple threads.

## Purpose
Concurrency primitives are essential for multi-threaded systems — web servers, data pipelines, and monitoring systems all need thread-safe counters. Tests understanding of **locks**, **atomic operations**, and **race condition prevention**.

## Pseudocode
```
class ThreadSafeCounter:
    init():
        value = 0
        lock = Lock()

    increment():
        with lock:
            value += 1

    get():
        with lock:
            return value
```

## Complexity
- **Time:** O(1) per operation (with lock acquisition overhead)
- **Space:** O(1)

## Key Concepts
- Mutex/Lock-based synchronization
- Critical section protection
- Concurrent correctness verification
