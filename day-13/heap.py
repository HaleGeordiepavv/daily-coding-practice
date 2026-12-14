"""Day 13: min-heap.

A minimal min-heap backed by a plain list: push, pop, peek and
heapify, with sift-up / sift-down keeping the smallest element
at the root.
"""


class MinHeap:
    """Min-heap where the smallest element is always on top."""

    def __init__(self, items=None) -> None:
        self._data = list(items) if items else []
        for i in range(len(self._data) // 2 - 1, -1, -1):
            self._sift_down(i)

    def push(self, value) -> None:
        self._data.append(value)
        self._sift_up(len(self._data) - 1)

    def pop(self):
        if not self._data:
            raise IndexError("pop from empty heap")
        top = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            self._sift_down(0)
        return top

    def peek(self):
        if not self._data:
            raise IndexError("peek from empty heap")
        return self._data[0]

    def size(self) -> int:
        return len(self._data)

    def is_empty(self) -> bool:
        return not self._data

    def _sift_up(self, index: int) -> None:
        while index > 0:
            parent = (index - 1) // 2
            if self._data[index] < self._data[parent]:
                self._data[index], self._data[parent] = (
                    self._data[parent],
                    self._data[index],
                )
                index = parent
            else:
                break

    def _sift_down(self, index: int) -> None:
        size = len(self._data)
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index
            if left < size and self._data[left] < self._data[smallest]:
                smallest = left
            if right < size and self._data[right] < self._data[smallest]:
                smallest = right
            if smallest == index:
                break
            self._data[index], self._data[smallest] = (
                self._data[smallest],
                self._data[index],
            )
            index = smallest


def _check_heap_property(heap: MinHeap) -> None:
    data = heap._data
    for i, value in enumerate(data):
        left = 2 * i + 1
        right = 2 * i + 2
        if left < len(data):
            assert value <= data[left]
        if right < len(data):
            assert value <= data[right]


if __name__ == "__main__":
    heap = MinHeap()
    assert heap.is_empty() and heap.size() == 0
    try:
        heap.pop()
    except IndexError:
        pass
    else:
        raise AssertionError("pop on empty heap should raise")

    for value in [5, 3, 8, 1, 9, 2]:
        heap.push(value)
        _check_heap_property(heap)
    assert heap.peek() == 1
    assert heap.size() == 6

    assert [heap.pop() for _ in range(heap.size())] == [1, 2, 3, 5, 8, 9]
    assert heap.is_empty()

    heap = MinHeap([7, 4, 6, 1, 3])
    _check_heap_property(heap)
    assert heap.peek() == 1
    assert [heap.pop() for _ in range(heap.size())] == [1, 3, 4, 6, 7]

    heap = MinHeap()
    heap.push(2)
    heap.push(2)
    heap.push(1)
    assert heap.pop() == 1
    assert heap.pop() == 2
    assert heap.peek() == 2

    print("All min-heap checks passed.")
