# Day 25: 拓扑排序

Kahn 算法：反复取出入度为 0（无依赖阻塞）的节点并删掉它的出边；
剩下的节点入度永不归零，说明有环、无合法顺序。

## 运行

```bash
python3 day-25/topological_sort.py
```
