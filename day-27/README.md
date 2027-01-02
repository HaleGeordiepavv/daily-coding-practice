# Day 27: LRU 缓存

哈希表（Day 12）管 O(1) 查找，双向链表（Day 10）管新旧顺序：
命中移到队首，淘汰删队尾。单靠任何一个都做不到两个 O(1)。

## 运行

```bash
python3 day-27/lru_cache.py
```
