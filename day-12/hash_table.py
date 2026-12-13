"""Day 12: hash table.

A minimal hash table with separate chaining: put, get, remove,
contains and size, plus automatic resizing when the load factor
gets too high.
"""


class HashTable:
    """Hash table with chaining (duplicates overwrite the old value)."""

    def __init__(self, capacity=8) -> None:
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, key) -> int:
        return hash(key) % self._capacity

    def put(self, key, value) -> None:
        bucket = self._buckets[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self._size += 1
        if self._size / self._capacity > 0.75:
            self._resize()

    def get(self, key, default=None):
        bucket = self._buckets[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                return pair[1]
        return default

    def remove(self, key) -> bool:
        bucket = self._buckets[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                bucket.remove(pair)
                self._size -= 1
                return True
        return False

    def contains(self, key) -> bool:
        return self._has_key(key)

    def _has_key(self, key) -> bool:
        bucket = self._buckets[self._index(key)]
        return any(pair[0] == key for pair in bucket)

    def size(self) -> int:
        return self._size

    def keys(self):
        return [pair[0] for bucket in self._buckets for pair in bucket]

    def _resize(self) -> None:
        old_buckets = self._buckets
        self._capacity *= 2
        self._buckets = [[] for _ in range(self._capacity)]
        self._size = 0
        for bucket in old_buckets:
            for key, value in bucket:
                self.put(key, value)


if __name__ == "__main__":
    table = HashTable()
    assert table.size() == 0
    assert table.get("missing") is None
    assert table.get("missing", "fallback") == "fallback"
    assert table.contains("missing") is False
    assert table.remove("missing") is False

    table.put("apple", 3)
    table.put("banana", 5)
    table.put("cherry", 7)
    assert table.size() == 3
    assert table.get("apple") == 3
    assert table.get("banana") == 5
    assert table.contains("cherry") is True

    # Overwriting an existing key updates the value, size unchanged.
    table.put("apple", 10)
    assert table.get("apple") == 10
    assert table.size() == 3

    # Keys that map to None as a value are still "contained".
    table.put("none-value", None)
    assert table.contains("none-value") is True
    assert table.get("none-value") is None

    assert table.remove("banana") is True
    assert table.get("banana") is None
    assert table.contains("banana") is False
    assert table.size() == 3
    assert sorted(table.keys()) == ["apple", "cherry", "none-value"]

    # Enough inserts to force at least one resize: nothing is lost.
    big = HashTable()
    for i in range(100):
        big.put(f"key-{i}", i * 2)
    assert big.size() == 100
    for i in range(100):
        assert big.get(f"key-{i}") == i * 2
    assert big.contains("key-99") is True
    assert big.remove("key-50") is True
    assert big.size() == 99

    print("All hash table checks passed.")
