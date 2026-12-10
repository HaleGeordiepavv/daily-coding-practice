# Day 9: Queue

用 `collections.deque` 实现一个队列（先进先出），并用它按到达顺序处理任务。

## 做法

- `Queue`：`enqueue` 入队、`dequeue` 出队、`front` 查看队首、`is_empty`、`size`，空队列 `dequeue`/`front` 会抛出 `IndexError`
- 任务处理：所有任务先入队，再按入队顺序依次出队处理，先到先处理

## 运行

```bash
python3 day-09/queue.py
```

文件中包含 `assert` 自测，运行成功会输出 `All queue checks passed.`。
