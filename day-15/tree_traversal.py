"""Day 15: binary tree traversals.

Pre-order, in-order and post-order in both recursive and iterative
(stack) form, plus level-order (queue) traversal. Works on any
binary tree, not just a search tree.
"""

from collections import deque


class TreeNode:
    def __init__(self, value, left=None, right=None) -> None:
        self.value = value
        self.left = left
        self.right = right


# --- recursive ---

def preorder_recursive(root) -> list:
    if root is None:
        return []
    return [root.value] + preorder_recursive(root.left) + preorder_recursive(root.right)


def inorder_recursive(root) -> list:
    if root is None:
        return []
    return inorder_recursive(root.left) + [root.value] + inorder_recursive(root.right)


def postorder_recursive(root) -> list:
    if root is None:
        return []
    return postorder_recursive(root.left) + postorder_recursive(root.right) + [root.value]


# --- iterative (explicit stack) ---

def preorder_iterative(root) -> list:
    result, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        result.append(node.value)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return result


def inorder_iterative(root) -> list:
    result, stack, current = [], [], root
    while current or stack:
        while current:
            stack.append(current)
            current = current.left
        current = stack.pop()
        result.append(current.value)
        current = current.right
    return result


def postorder_iterative(root) -> list:
    result, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        result.append(node.value)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return result[::-1]  # root-right-left reversed is left-right-root


def level_order(root) -> list:
    """Breadth-first, one list per depth."""
    if root is None:
        return []
    levels, queue = [], deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.value)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        levels.append(level)
    return levels


if __name__ == "__main__":
    #        1
    #      /   \
    #     2     3
    #    / \     \
    #   4   5     6
    tree = TreeNode(
        1,
        TreeNode(2, TreeNode(4), TreeNode(5)),
        TreeNode(3, None, TreeNode(6)),
    )

    assert preorder_recursive(tree) == [1, 2, 4, 5, 3, 6]
    assert inorder_recursive(tree) == [4, 2, 5, 1, 3, 6]
    assert postorder_recursive(tree) == [4, 5, 2, 6, 3, 1]

    assert preorder_iterative(tree) == preorder_recursive(tree)
    assert inorder_iterative(tree) == inorder_recursive(tree)
    assert postorder_iterative(tree) == postorder_recursive(tree)

    assert level_order(tree) == [[1], [2, 3], [4, 5, 6]]

    # edge cases
    assert preorder_recursive(None) == []
    assert inorder_iterative(None) == []
    assert postorder_iterative(None) == []
    assert level_order(None) == []
    single = TreeNode(7)
    assert preorder_iterative(single) == [7]
    assert level_order(single) == [[7]]

    # skewed tree: only right children
    chain = TreeNode(1, None, TreeNode(2, None, TreeNode(3)))
    assert inorder_iterative(chain) == [1, 2, 3]
    assert postorder_iterative(chain) == [3, 2, 1]
    assert level_order(chain) == [[1], [2], [3]]

    print("All tree traversal checks passed.")
    print("level_order() =", level_order(tree))
