# Day 12: Hash Table（哈希表）

实现一个用链地址法（separate chaining）解决冲突的哈希表，支持插入、查找、删除、包含判断和自动扩容。

## 做法

- `HashTable`：内部是定长桶数组，每个桶存一个键值对列表；`_index` 用内置 `hash(key) % capacity` 算桶号
- `put`：键已存在就覆盖旧值（大小不变），新键追加到桶里；负载因子超过 0.75 就翻倍扩容并重新哈希
- `get`：查不到返回 `default`（默认 `None`）
- `remove`：删到返回 `True`，键不存在返回 `False`
- `contains`：按桶内实际存在判断，存 `None` 值的键也算存在
- `size` / `keys`：查看元素数和全部键

## 运行

```bash
python3 day-12/hash_table.py
```

文件中包含 `assert` 自测，运行成功会输出 `All hash table checks passed.`。
