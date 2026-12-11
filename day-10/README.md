# Day 10: Linked List

实现一个单向链表，支持在尾部追加、头部插入、查找、删除和反转。

## 做法

- `Node`：一个节点存 `value` 和指向下一个节点的 `next`
- `LinkedList`：`append` 追加到尾部、`prepend` 插入到头部、`find` 按值查找、`remove` 删除第一个匹配节点、`reverse` 原地反转链表、`size` / `to_list` 查看长度和内容
- 删除不存在的值返回 `False`，不报错；空链表查找和删除都安全

## 运行

```bash
python3 day-10/linked_list.py
```

文件中包含 `assert` 自测，运行成功会输出 `All linked list checks passed.`。
