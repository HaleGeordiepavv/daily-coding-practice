"""Day 27: LRU cache.

Hash map (Day 12) for O(1) lookup plus a doubly linked list
(Day 10) ordered by recency: touching a node moves it to the
front, and eviction drops the tail. Neither structure alone
gives both operations in O(1); together they do.
"""


class _Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key=None, value=None):
        self.key, self.value = key, value
        self.prev = self.next = None


class LRUCache:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self.map = {}
        self.head, self.tail = _Node(), _Node()  # sentinels
        self.head.next, self.tail.prev = self.tail, self.head

    def _unlink(self, node):
        node.prev.next, node.next.prev = node.next, node.prev

    def _push_front(self, node):
        node.next, node.prev = self.head.next, self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        node = self.map.get(key)
        if node is None:
            return -1
        self._unlink(node)
        self._push_front(node)
        return node.value

    def put(self, key, value):
        node = self.map.get(key)
        if node is not None:
            node.value = value
            self._unlink(node)
            self._push_front(node)
            return
        node = _Node(key, value)
        self.map[key] = node
        self._push_front(node)
        if len(self.map) > self.capacity:
            evicted = self.tail.prev
            self._unlink(evicted)
            del self.map[evicted.key]


if __name__ == "__main__":
    cache = LRUCache(2)
    cache.put(1, 10)
    cache.put(2, 20)
    assert cache.get(1) == 10  # 1 now most recent
    cache.put(3, 30)  # evicts 2
    assert cache.get(2) == -1
    assert cache.get(3) == 30
    cache.put(1, 11)  # update, no eviction
    cache.put(4, 40)  # evicts 3
    assert cache.get(3) == -1
    assert cache.get(1) == 11
    assert cache.get(99) == -1
    print("All LRU-cache checks passed.")
