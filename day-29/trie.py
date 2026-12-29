"""Day 29: 数据结构——Trie（前缀树）。

实现一棵前缀树，支持 insert(word) 插入单词、search(word)
判断完整单词是否存在、starts_with(prefix) 判断是否有单词
以给定前缀开头。单词只含小写字母。

核心想法：每个节点存「子节点字典 + 是否单词结尾」。插入时
沿字符逐层建节点；查找时沿字符逐层走，走不下去即不存在；
search 还要多看一步结尾标记，starts_with 只要求路径存在。
附带列出所有以某前缀开头的单词的进阶版本（DFS 收集）。
"""

from __future__ import annotations


class _Node:
    __slots__ = ("children", "is_end")

    def __init__(self) -> None:
        self.children: dict[str, _Node] = {}
        self.is_end = False


class Trie:
    def __init__(self) -> None:
        self.root = _Node()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, _Node())
        node.is_end = True

    def _walk(self, text: str) -> _Node | None:
        node = self.root
        for ch in text:
            nxt = node.children.get(ch)
            if nxt is None:
                return None
            node = nxt
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) is not None

    def words_with_prefix(self, prefix: str) -> list[str]:
        """进阶：DFS 收集所有以 prefix 开头的完整单词（字典序）。"""
        node = self._walk(prefix)
        if node is None:
            return []
        result: list[str] = []

        def dfs(current: _Node, built: str) -> None:
            if current.is_end:
                result.append(built)
            for ch in sorted(current.children):
                dfs(current.children[ch], built + ch)

        dfs(node, prefix)
        return result


if __name__ == "__main__":
    import random

    trie = Trie()
    trie.insert("apple")
    assert trie.search("apple")
    assert not trie.search("app")
    assert trie.starts_with("app")
    trie.insert("app")
    assert trie.search("app")
    assert trie.words_with_prefix("app") == ["app", "apple"]

    rng = random.Random(20261229)
    for _ in range(300):
        words = set()
        t = Trie()
        for _ in range(rng.randint(0, 20)):
            w = "".join(rng.choice("abc") for _ in range(rng.randint(1, 5)))
            words.add(w)
            t.insert(w)
        for _ in range(30):
            probe = "".join(rng.choice("abc") for _ in range(rng.randint(1, 5)))
            assert t.search(probe) == (probe in words), (words, probe)
            assert t.starts_with(probe) == any(w.startswith(probe) for w in words), (words, probe)
            assert t.words_with_prefix(probe) == sorted(w for w in words if w.startswith(probe))
    print("SELFTEST_OK")
