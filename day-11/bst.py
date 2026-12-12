"""Day 11: binary search tree.

A minimal binary search tree with insert, find, the three depth-first
traversals (inorder, preorder, postorder), min/max lookup and height.
"""


class TreeNode:
    """One node in the tree."""

    def __init__(self, value, left=None, right=None) -> None:
        self.value = value
        self.left = left
        self.right = right


class BinarySearchTree:
    """Binary search tree (duplicates are ignored)."""

    def __init__(self) -> None:
        self.root = None
        self._size = 0

    def insert(self, value) -> None:
        if self.root is None:
            self.root = TreeNode(value)
            self._size += 1
            return
        current = self.root
        while True:
            if value == current.value:
                return
            if value < current.value:
                if current.left is None:
                    current.left = TreeNode(value)
                    self._size += 1
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = TreeNode(value)
                    self._size += 1
                    return
                current = current.right

    def find(self, value):
        current = self.root
        while current is not None:
            if value == current.value:
                return current
            current = current.left if value < current.value else current.right
        return None

    def inorder(self) -> list:
        result = []
        self._walk(self.root, result, "inorder")
        return result

    def preorder(self) -> list:
        result = []
        self._walk(self.root, result, "preorder")
        return result

    def postorder(self) -> list:
        result = []
        self._walk(self.root, result, "postorder")
        return result

    def _walk(self, node, result, order) -> None:
        if node is None:
            return
        if order == "preorder":
            result.append(node.value)
        self._walk(node.left, result, order)
        if order == "inorder":
            result.append(node.value)
        self._walk(node.right, result, order)
        if order == "postorder":
            result.append(node.value)

    def min_value(self):
        if self.root is None:
            return None
        current = self.root
        while current.left is not None:
            current = current.left
        return current.value

    def max_value(self):
        if self.root is None:
            return None
        current = self.root
        while current.right is not None:
            current = current.right
        return current.value

    def height(self) -> int:
        return self._height(self.root)

    def _height(self, node) -> int:
        if node is None:
            return 0
        return 1 + max(self._height(node.left), self._height(node.right))

    def size(self) -> int:
        return self._size


if __name__ == "__main__":
    bst = BinarySearchTree()
    assert bst.inorder() == []
    assert bst.find(5) is None
    assert bst.min_value() is None
    assert bst.height() == 0

    for value in [5, 3, 7, 2, 4, 6, 8]:
        bst.insert(value)
    assert bst.size() == 7
    assert bst.inorder() == [2, 3, 4, 5, 6, 7, 8]
    assert bst.preorder() == [5, 3, 2, 4, 7, 6, 8]
    assert bst.postorder() == [2, 4, 3, 6, 8, 7, 5]
    assert bst.find(4).value == 4
    assert bst.find(99) is None
    assert bst.min_value() == 2
    assert bst.max_value() == 8
    assert bst.height() == 3

    bst.insert(5)  # duplicate: ignored, size unchanged
    assert bst.size() == 7
    assert bst.inorder() == [2, 3, 4, 5, 6, 7, 8]

    print("All binary search tree checks passed.")
    print("inorder() =", bst.inorder())
