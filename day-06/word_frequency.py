"""Day 6: word frequency（字典统计——词频统计）。

统计一段文本里每个单词出现的次数：先把文本转小写、去掉标点，
按空白切分，再用字典累加计数。最后按次数从高到低输出。
"""

import re
from collections import Counter


def word_frequency(text: str) -> dict[str, int]:
    """Return a dict mapping each word in text to its count."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    return dict(Counter(words))


def top_words(text: str, n: int = 3) -> list[tuple[str, int]]:
    """Return the n most frequent words, sorted by count desc, then word asc."""
    counts = word_frequency(text)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]


def main() -> None:
    text = "the cat sat on the mat, the dog sat on the log."
    for word, count in top_words(text, 3):
        print(f"{word}: {count}")


if __name__ == "__main__":
    # 自测
    assert word_frequency("") == {}
    assert word_frequency("hello") == {"hello": 1}
    assert word_frequency("Hello hello HELLO") == {"hello": 3}
    assert word_frequency("one, two; two: three three three!") == {
        "one": 1,
        "two": 2,
        "three": 3,
    }
    assert word_frequency("a1 a1 b2") == {"a1": 2, "b2": 1}
    assert top_words("b a b a c", 2) == [("a", 2), ("b", 2)]
    assert top_words("x y z", 5) == [("x", 1), ("y", 1), ("z", 1)]
    main()
