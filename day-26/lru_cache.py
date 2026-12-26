"""Day 26: 数据结构——LRU 缓存。

实现一个容量为 capacity 的缓存，支持 get(key) 与 put(key, value)，
两者都要 O(1)：get 命中返回 value 并把该键标记为最近使用，
未命中返回 -1；put 插入或更新并标记最近使用，容量超限时
淘汰最久未使用的键。

核心想法：哈希表负责 O(1) 查找，双向链表负责 O(1) 调整顺序。
这里用 OrderedDict 一体完成：move_to_end 标记最近使用，
popitem(last=False) 淘汰最久未用。附带手写双向链表版本，
把 OrderedDict 内部做的事情摊开写一遍。
"""

from collections import OrderedDict


class LRUCache:
    """OrderedDict 版：字典保序 + 两端操作都是 O(1)。"""

    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.cache: OrderedDict[int, int] = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


class _Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key: int = 0, value: int = 0) -> None:
        self.key = key
        self.value = value
        self.prev: _Node | None = None
        self.next: _Node | None = None


class LRUCacheManual:
    """手写版：哈希表 + 双向链表，哨兵头尾简化边界。"""

    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.map: dict[int, _Node] = {}
        self.head = _Node()  # 哨兵：head.next 是最久未用
        self.tail = _Node()  # 哨兵：tail.prev 是最近使用
        self.head.next = self.tail
        self.tail.prev = self.head

    def _detach(self, node: _Node) -> None:
        node.prev.next = node.next  # type: ignore[union-attr]
        node.next.prev = node.prev  # type: ignore[union-attr]

    def _push_back(self, node: _Node) -> None:
        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev.next = node  # type: ignore[union-attr]
        self.tail.prev = node

    def get(self, key: int) -> int:
        node = self.map.get(key)
        if node is None:
            return -1
        self._detach(node)
        self._push_back(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        node = self.map.get(key)
        if node is not None:
            node.value = value
            self._detach(node)
            self._push_back(node)
            return
        node = _Node(key, value)
        self.map[key] = node
        self._push_back(node)
        if len(self.map) > self.capacity:
            victim = self.head.next
            self._detach(victim)  # type: ignore[arg-type]
            del self.map[victim.key]  # type: ignore[union-attr]


if __name__ == "__main__":
    import random

    for cls in (LRUCache, LRUCacheManual):
        cache = cls(2)
        cache.put(1, 1)
        cache.put(2, 2)
        assert cache.get(1) == 1
        cache.put(3, 3)  # 淘汰 2
        assert cache.get(2) == -1
        cache.put(4, 4)  # 淘汰 1
        assert cache.get(1) == -1
        assert cache.get(3) == 3
        assert cache.get(4) == 4
        cache.put(3, 30)  # 更新已有键并刷新顺序
        cache.put(5, 5)  # 淘汰 4
        assert cache.get(4) == -1
        assert cache.get(3) == 30

    # 随机操作序列与朴素列表模型对照（列表尾部 = 最近使用）
    rng = random.Random(20261226)
    for _ in range(300):
        capacity = rng.randint(1, 5)
        caches = [LRUCache(capacity), LRUCacheManual(capacity)]
        model: list[tuple[int, int]] = []
        for _ in range(60):
            key = rng.randint(0, 6)
            if rng.random() < 0.5:
                expected = -1
                for i, (k, v) in enumerate(model):
                    if k == key:
                        expected = v
                        model.append(model.pop(i))
                        break
                for c in caches:
                    assert c.get(key) == expected, (capacity, key)
            else:
                value = rng.randint(0, 99)
                model = [(k, v) for k, v in model if k != key]
                model.append((key, value))
                if len(model) > capacity:
                    model.pop(0)
                for c in caches:
                    c.put(key, value)
    print("SELFTEST_OK")
