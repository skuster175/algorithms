"""LRU Cache — O(1) get and put with eviction."""


class _Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key: int = 0, value: int = 0):
        self.key = key
        self.value = value
        self.prev: "_Node | None" = None
        self.next: "_Node | None" = None


class LRUCache:
    """Least Recently Used cache with O(1) get and put."""

    def __init__(self, capacity: int):
        self.capacity = capacity
        self._map: dict[int, _Node] = {}
        self._head = _Node()  # sentinel
        self._tail = _Node()  # sentinel
        self._head.next = self._tail
        self._tail.prev = self._head

    def _remove(self, node: _Node) -> None:
        assert node.prev is not None and node.next is not None
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_front(self, node: _Node) -> None:
        node.prev = self._head
        node.next = self._head.next
        assert self._head.next is not None
        self._head.next.prev = node
        self._head.next = node

    def get(self, key: int) -> int:
        """Get value by key, returning -1 if not found. Marks as recently used."""
        if key not in self._map:
            return -1
        node = self._map[key]
        self._remove(node)
        self._add_front(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        """Insert or update key-value pair. Evicts LRU if at capacity."""
        if key in self._map:
            node = self._map[key]
            node.value = value
            self._remove(node)
            self._add_front(node)
        else:
            if len(self._map) >= self.capacity:
                lru = self._tail.prev
                assert lru is not None and lru is not self._head
                self._remove(lru)
                del self._map[lru.key]
            node = _Node(key, value)
            self._map[key] = node
            self._add_front(node)
