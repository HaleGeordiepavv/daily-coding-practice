# Day 5: Binary Search

在已排序的列表中查找目标值，返回它的下标；不存在时返回 `-1`。

## 做法

- 维护左右边界 `lo`、`hi`，每次取中间下标 `mid`
- 中间值等于目标时返回下标；小于目标则在右半部分继续找；大于目标则在左半部分继续找
- 边界交叉仍未找到时返回 `-1`，时间复杂度 O(log n)

## 运行

```bash
python3 day-05/binary_search.py
```

文件中包含 `assert` 自测，运行成功会输出 `All binary search checks passed.`。
