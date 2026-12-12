# Day 11: Binary Search Tree

实现一个二叉搜索树，支持插入、查找、中序/前序/后序遍历、最小值/最大值和树高。

## 做法

- `TreeNode`：一个节点存 `value` 和左右子节点 `left` / `right`
- `BinarySearchTree`：`insert` 按大小插入（重复值忽略）、`find` 按值查找、`inorder` / `preorder` / `postorder` 三种深度优先遍历、`min_value` / `max_value` 查两端、`height` 查树高、`size` 查看节点数
- 空树查找、最小值、最大值都安全，返回 `None`；树高空树为 0

## 运行

```bash
python3 day-11/bst.py
```

文件中包含 `assert` 自测，运行成功会输出 `All binary search tree checks passed.`。
