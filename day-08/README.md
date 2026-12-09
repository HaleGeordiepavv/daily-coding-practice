# Day 8: Stack

用列表实现一个栈（后进先出），并用它检查括号是否配对。

## 做法

- `Stack`：`push` 入栈、`pop` 出栈、`peek` 查看栈顶、`is_empty`、`size`，空栈 `pop`/`peek` 会抛出 `IndexError`
- 括号检查：遇到左括号入栈，遇到右括号时弹出栈顶比对，不匹配或栈已空即返回 `False`，最后栈为空才算配对

## 运行

```bash
python3 day-08/stack.py
```

文件中包含 `assert` 自测，运行成功会输出 `All stack checks passed.`。
