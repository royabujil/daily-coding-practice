# Day 33：Dijkstra 最短路径

## 做法

二叉堆版 Dijkstra 求非负权图单源最短距离，附前驱回溯路径版，与 Bellman-Ford 朴素松弛对照。

## 运行方法

```bash
python3 day-33/dijkstra.py
```

## 自测

文件里有 `assert` 自测：经典例子加 300 组随机图与 Bellman-Ford 对照，并校验回溯路径的代价与距离一致，运行通过即自测通过。
