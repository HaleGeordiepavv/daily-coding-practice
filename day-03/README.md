# Day 3: Prime Check

判断一个整数是否为素数，并列出指定上限内的全部素数。

## 做法

- 小于 2 的数不是素数；2 是素数；大于 2 的偶数不是素数
- 其余情况用 3、5、7…… 试除到平方根，整除即不是素数

## 运行

```bash
python3 day-03/prime.py
```

文件中包含 `assert` 自测，运行成功会输出 `All prime checks passed.` 及 30 以内的素数。
