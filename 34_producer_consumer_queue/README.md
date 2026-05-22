# Producer-Consumer Queue

**Difficulty:** Medium

## Description
Implement a bounded, thread-safe producer-consumer queue. Producers block when the queue is full; consumers block when empty. Support `put(item)`, `get()`, and graceful shutdown.

## Purpose
The producer-consumer pattern is fundamental in concurrent systems — message queues, task dispatchers, and pipeline architectures. Tests understanding of **condition variables**, **bounded buffers**, and **graceful shutdown signaling**.

## Pseudocode
```
class BoundedQueue:
    init(capacity):
        buffer = deque()
        lock = Lock()
        not_empty = Condition(lock)
        not_full = Condition(lock)
        closed = False

    put(item):
        with lock:
            while len(buffer) == capacity and not closed:
                not_full.wait()
            if closed: raise Closed
            buffer.append(item)
            not_empty.notify()

    get():
        with lock:
            while len(buffer) == 0 and not closed:
                not_empty.wait()
            if len(buffer) == 0: raise Closed
            item = buffer.popleft()
            not_full.notify()
            return item
```

## Complexity
- **Time:** O(1) per put/get (excluding wait time)
- **Space:** O(capacity)

## Key Concepts
- Bounded buffer
- Condition variables for signaling
- Graceful shutdown
