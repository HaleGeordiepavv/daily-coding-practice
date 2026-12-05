# Day 4: Sorting (Merge Sort)

用归并排序把一个数字列表按升序排列，不直接用内置的 `sorted()` 做排序本身。

## 做法

- 递归把列表对半拆分，直到只剩 0 或 1 个元素
- 合并两个已排序的子列表：每次取两边中较小的一个，依次追加
- 合并完剩余元素，得到完整有序列表

## 运行

```bash
python3 day-04/sort.py
```

文件中包含 `assert` 自测，运行成功会输出 `All sorting checks passed.`。
