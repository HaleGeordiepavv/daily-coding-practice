# Day 6: Word Frequency Count

统计一段文本里每个单词出现的次数，忽略大小写和标点，按出现次数从高到低排序（次数相同时按字母顺序）。

## 做法

- 用正则表达式取出所有字母数字单词，并统一转小写
- 用 `collections.Counter` 统计每个单词的次数
- 按 `(-次数, 单词)` 排序，次数高的在前，次数相同时字母顺序在前

## 运行

```bash
python3 day-06/word_count.py
```

文件中包含 `assert` 自测，运行成功会输出 `All word count checks passed.`。
