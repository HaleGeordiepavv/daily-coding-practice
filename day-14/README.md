# Day 14: Graph Traversal（图遍历：BFS / DFS）

实现一个邻接表表示的无向图，支持广度优先遍历、深度优先遍历和无权最短路径。

## 做法

- `Graph`：内部是字典，键是顶点，值是邻居列表；`add_edge` 双向加边且不重复
- `bfs`：用队列（`collections.deque`）逐层访问，`seen` 集合防重复，返回访问顺序
- `dfs`：用栈迭代实现（不用递归），邻居逆序入栈以保持插入顺序访问
- `shortest_path`：BFS 时记录每个顶点的父节点，到达目标后沿父指针回溯；不可达返回 `None`
- 未知顶点：`bfs` / `dfs` 返回空列表，`shortest_path` 返回 `None`

## 运行

```bash
python3 day-14/graph.py
```

文件中包含 `assert` 自测，运行成功会输出 `All graph checks passed.`。
