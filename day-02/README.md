# Day 2: Palindrome Check

判断一个字符串是否为回文，忽略大小写、空格和标点。

## 做法

- 只保留字母和数字，并统一转小写
- 将处理后的字符列表与反转后的列表比较，相同即为回文

## 运行

```bash
python3 day-02/palindrome.py
```

运行成功会输出 `All palindrome checks passed.`，文件中包含 `assert` 自测。
