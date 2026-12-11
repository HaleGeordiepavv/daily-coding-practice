"""Day 10: singly linked list.

A minimal singly linked list with append, prepend, find, remove
and reverse, plus a helper to view it as a plain list.
"""


class Node:
    """One link in the chain."""

    def __init__(self, value, next_node=None) -> None:
        self.value = value
        self.next = next_node


class LinkedList:
    """Singly linked list."""

    def __init__(self) -> None:
        self.head = None
        self._size = 0

    def append(self, value) -> None:
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = node
        self._size += 1

    def prepend(self, value) -> None:
        self.head = Node(value, self.head)
        self._size += 1

    def find(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next
        return None

    def remove(self, value) -> bool:
        if self.head is None:
            return False
        if self.head.value == value:
            self.head = self.head.next
            self._size -= 1
            return True
        current = self.head
        while current.next is not None:
            if current.next.value == value:
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        return False

    def reverse(self) -> None:
        previous = None
        current = self.head
        while current is not None:
            following = current.next
            current.next = previous
            previous = current
            current = following
        self.head = previous

    def size(self) -> int:
        return self._size

    def to_list(self) -> list:
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values


if __name__ == "__main__":
    ll = LinkedList()
    assert ll.size() == 0
    assert ll.to_list() == []
    assert ll.find(1) is None
    assert ll.remove(1) is False

    ll.append(1)
    ll.append(2)
    ll.append(3)
    assert ll.to_list() == [1, 2, 3]
    assert ll.size() == 3

    ll.prepend(0)
    assert ll.to_list() == [0, 1, 2, 3]
    assert ll.find(2).value == 2
    assert ll.find(99) is None

    assert ll.remove(0) is True
    assert ll.to_list() == [1, 2, 3]
    assert ll.remove(2) is True
    assert ll.to_list() == [1, 3]
    assert ll.remove(99) is False
    assert ll.size() == 2

    ll.reverse()
    assert ll.to_list() == [3, 1]
    ll.append(4)
    ll.reverse()
    assert ll.to_list() == [4, 1, 3]

    print("All linked list checks passed.")
    print("to_list() =", ll.to_list())
