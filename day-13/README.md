# Day 13: Min-Heap（最小堆）

实现一个用数组表示的最小堆，支持插入、取最小值、删除最小值和从列表建堆。

## 做法

- `MinHeap`：内部是一个列表，父节点下标 `i` 的左右孩子是 `2i+1` / `2i+2`，堆顶永远是最小值
- `push`：追加到末尾再向上调整（sift-up）
- `pop`：取出堆顶，把末尾元素移到堆顶再向下调整（sift-down）；空堆抛 `IndexError`
- `peek`：只看堆顶不删除
- `__init__(items)`：直接传列表建堆，从最后一个非叶子节点开始逐个向下调整
- `size` / `is_empty`：查看元素数和是否为空

## 运行

```bash
python3 day-13/heap.py
```

文件中包含 `assert` 自测，运行成功会输出 `All min-heap checks passed.`。
