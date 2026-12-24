# Day 18: Dynamic Programming

动态规划入门三题：爬楼梯、打家劫舍、凑零钱。共同套路是先定义状态，再写转移——大问题的答案由小一号的同类问题拼出来，按顺序填好，小的先算完。

## 做法

- 爬楼梯：`ways(i) = ways(i-1) + ways(i-2)`，最后一步要么跨 1 级、要么跨 2 级；只用到前两个值，两个变量就够，不用整张表
- 打家劫舍：`best(i) = max(best(i-1), best(i-2) + amounts[i])`，这间不偷，或者偷这间加隔一间的最优
- 凑零钱：`best(a) = 1 + min(best(a - coin))`，金额从小到大填，算 `best(a)` 时所有 `best(a - coin)` 都已定型；凑不出的金额保留哨兵值，最后返回 -1

和前面题目的关系：爬楼梯的转移就是 Day 7 递归的斐波那契，只是自底向上填表避免重复计算；凑零钱是明天 Day 19 二维背包的一维预演。

## 运行

```bash
python3 day-18/dynamic_programming.py
```

文件中包含 `assert` 自测，运行成功会输出 `All dynamic-programming checks passed.`。
