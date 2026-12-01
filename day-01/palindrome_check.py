"""Day 1: palindrome check（回文判断）.

判断一个字符串忽略大小写和非字母数字字符后，正读反读是否相同。
"""

def is_palindrome(s: str) -> bool:
    """Return True if s is a palindrome, ignoring case and non-alphanumerics."""
    cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]


def main() -> None:
    for word in ["racecar", "RaceCar", "A man, a plan, a canal: Panama", "hello", "12321"]:
        print(f"{word!r}: {is_palindrome(word)}")


if __name__ == "__main__":
    # 自测
    assert is_palindrome("racecar")
    assert is_palindrome("RaceCar")
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert is_palindrome("No 'x' in Nixon")
    assert is_palindrome("")
    assert is_palindrome("a")
    assert is_palindrome("12321")
    assert not is_palindrome("hello")
    assert not is_palindrome("12345")
    main()
