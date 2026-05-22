# LRU Cache

**Difficulty:** Medium

## Description
Design a data structure that follows the constraints of a Least Recently Used (LRU) cache. Support `get(key)` and `put(key, value)` operations, both in O(1) time. When the cache reaches capacity, evict the least recently used item.

## Purpose
LRU caches are ubiquitous in systems design — from CPU caches to web server session stores and database query caches. This tests **hash map + doubly linked list** combination for O(1) operations with ordering.

## Pseudocode
```
class LRUCache:
    init(capacity):
        self.cap = capacity
        self.map = {}         # key -> node
        self.head, self.tail = sentinel nodes

    get(key):
        if key not in map: return -1
        move node to head (most recent)
        return node.value

    put(key, value):
        if key in map:
            update value, move to head
        else:
            if len(map) == cap:
                evict tail.prev (least recent)
            insert new node at head
```

## Complexity
- **Time:** O(1) for both get and put
- **Space:** O(capacity)

## Key Concepts
- Hash map + doubly linked list
- Sentinel nodes for clean edge cases
- O(1) access with O(1) eviction
