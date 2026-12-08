# Day 7: Recursion

用递归实现阶乘和斐波那契数列。

## 做法

- 阶乘：`factorial(n) = n * factorial(n - 1)`，基准情形是 `n <= 1` 时返回 1
- 斐波那契：`fibonacci(n) = fibonacci(n - 1) + fibonacci(n - 2)`，基准情形是 `n <= 1` 时返回 `n`
- 负数输入会抛出 `ValueError`

## 运行

```bash
python3 day-07/recursion.py
```

文件中包含 `assert` 自测，运行成功会输出 `All recursion checks passed.`。
