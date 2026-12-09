"""Day 8: stack.

A simple stack (LIFO) built on a list, plus a balanced-brackets
checker that uses the stack.
"""


class Stack:
    """Last-in, first-out stack."""

    def __init__(self) -> None:
        self._items: list = []

    def push(self, item) -> None:
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def size(self) -> int:
        return len(self._items)


def is_balanced(text: str) -> bool:
    """Return True when every bracket in text is correctly closed."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = Stack()
    for ch in text:
        if ch in "([{":
            stack.push(ch)
        elif ch in ")]}":
            if stack.is_empty() or stack.pop() != pairs[ch]:
                return False
    return stack.is_empty()


if __name__ == "__main__":
    s = Stack()
    assert s.is_empty()
    assert s.size() == 0
    s.push(1)
    s.push(2)
    s.push(3)
    assert s.size() == 3
    assert s.peek() == 3
    assert s.pop() == 3
    assert s.pop() == 2
    assert s.peek() == 1
    assert s.pop() == 1
    assert s.is_empty()
    try:
        s.pop()
    except IndexError:
        pass
    else:
        raise AssertionError("pop from empty stack should raise")

    assert is_balanced("()") is True
    assert is_balanced("([])") is True
    assert is_balanced("{[()]}") is True
    assert is_balanced("a + (b * [c - {d}])") is True
    assert is_balanced("") is True
    assert is_balanced("(") is False
    assert is_balanced(")") is False
    assert is_balanced("([)]") is False
    assert is_balanced("{[}") is False

    print("All stack checks passed.")
    print("is_balanced('{[()]}') =", is_balanced("{[()]}"))
    print("is_balanced('([)]') =", is_balanced("([)]"))
