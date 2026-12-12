"""Day 12: 滑动窗口（sliding window）——无重复字符的最长子串。

给定一个字符串，找出其中不含重复字符的最长子串的长度。
用字典记录每个字符最近一次出现的下标，窗口左边界只向前移动，
一次遍历即可完成，时间复杂度 O(n)。
"""

from __future__ import annotations


def longest_unique_substring(s: str) -> int:
    """返回 s 中无重复字符的最长子串长度。

    维护窗口 [left, right]，保证窗口内字符互不重复。遍历到字符 c 时，
    若 c 上次出现的位置还在窗口内，就把 left 跳到那个位置的下一位；
    否则窗口直接向右扩一格。每一步都更新最大长度。
    """
    last_seen: dict[str, int] = {}
    left = 0
    best = 0
    for right, c in enumerate(s):
        if c in last_seen and last_seen[c] >= left:
            left = last_seen[c] + 1
        last_seen[c] = right
        best = max(best, right - left + 1)
    return best


def longest_unique_substring_text(s: str) -> str:
    """返回无重复字符的最长子串本身（并列时取最先出现的那个）。"""
    last_seen: dict[str, int] = {}
    left = 0
    best_start = 0
    best_len = 0
    for right, c in enumerate(s):
        if c in last_seen and last_seen[c] >= left:
            left = last_seen[c] + 1
        last_seen[c] = right
        if right - left + 1 > best_len:
            best_len = right - left + 1
            best_start = left
    return s[best_start : best_start + best_len]


if __name__ == "__main__":
    # 经典例子
    assert longest_unique_substring("abcabcbb") == 3
    assert longest_unique_substring("bbbbb") == 1
    assert longest_unique_substring("pwwkew") == 3
    # 空字符串与单字符
    assert longest_unique_substring("") == 0
    assert longest_unique_substring("a") == 1
    # 全部不重复
    assert longest_unique_substring("abcdef") == 6
    # 重复字符在窗口外，不应误缩窗口
    assert longest_unique_substring("abba") == 2
    assert longest_unique_substring("tmmzuxt") == 5
    # 返回子串本身
    assert longest_unique_substring_text("abcabcbb") == "abc"
    assert longest_unique_substring_text("pwwkew") == "wke"
    assert longest_unique_substring_text("") == ""

    # 与暴力解对照：随机小字符串逐个子串检查
    import random

    def brute(s: str) -> int:
        best = 0
        for i in range(len(s)):
            seen: set[str] = set()
            for j in range(i, len(s)):
                if s[j] in seen:
                    break
                seen.add(s[j])
                best = max(best, j - i + 1)
        return best

    rng = random.Random(12)
    for _ in range(200):
        s = "".join(rng.choice("abcd") for _ in range(rng.randint(0, 14)))
        assert longest_unique_substring(s) == brute(s), s
        text = longest_unique_substring_text(s)
        assert len(text) == brute(s) and len(set(text)) == len(text) and text in s
    print("SELFTEST_OK")
