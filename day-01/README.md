# Day 1: FizzBuzz

输出 1 到 100 的数字，其中 3 的倍数输出 `Fizz`，5 的倍数输出 `Buzz`，同时是 3 和 5 的倍数输出 `FizzBuzz`。

## 做法

- 先判断是否同时被 3 和 5 整除（即被 15 整除），输出 `FizzBuzz`
- 再分别判断被 3、被 5 整除的情况
- 都不满足时输出数字本身

## 运行

```bash
python3 day-01/fizzbuzz.py
```

文件中包含 `assert` 自测，运行无报错即为通过。
