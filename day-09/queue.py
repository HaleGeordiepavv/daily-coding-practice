"""Day 9: queue.

A FIFO queue built on collections.deque, plus a small task-processing
simulation that shows items leaving in the order they arrived.
"""


from collections import deque


class Queue:
    """First-in, first-out queue."""

    def __init__(self) -> None:
        self._items: deque = deque()

    def enqueue(self, item) -> None:
        self._items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def front(self):
        if self.is_empty():
            raise IndexError("front from empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        return not self._items

    def size(self) -> int:
        return len(self._items)


def process_tasks(tasks):
    """Enqueue every task, then process them in arrival order."""
    queue = Queue()
    for task in tasks:
        queue.enqueue(task)
    processed = []
    while not queue.is_empty():
        processed.append(queue.dequeue())
    return processed


if __name__ == "__main__":
    q = Queue()
    assert q.is_empty()
    assert q.size() == 0

    q.enqueue("a")
    q.enqueue("b")
    q.enqueue("c")
    assert q.size() == 3
    assert q.front() == "a"
    assert q.dequeue() == "a"
    assert q.dequeue() == "b"
    assert q.front() == "c"
    assert q.size() == 1
    assert q.dequeue() == "c"
    assert q.is_empty()

    try:
        q.dequeue()
    except IndexError:
        pass
    else:
        raise AssertionError("dequeue on empty queue should raise IndexError")

    try:
        q.front()
    except IndexError:
        pass
    else:
        raise AssertionError("front on empty queue should raise IndexError")

    assert process_tasks(["print", "scan", "email"]) == ["print", "scan", "email"]
    assert process_tasks([]) == []

    print("All queue checks passed.")
    print("process_tasks(['a', 'b', 'c']) =", process_tasks(["a", "b", "c"]))
