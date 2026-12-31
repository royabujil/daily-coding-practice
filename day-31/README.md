# Day 31：最长递增子序列

## 做法

O(n^2) DP 以每个元素为结尾递推，附贪心加二分的 O(n log n) 版，与枚举全部子序列的暴力解对照。

## 运行方法

```bash
python3 day-31/longest_increasing_subsequence.py
```

## 自测

文件里有 `assert` 自测：经典例子加 300 组随机对照（与暴力解或独立模型比对），运行通过即自测通过。
