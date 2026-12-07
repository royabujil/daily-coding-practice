"""Day 7: stack（栈）——括号匹配。

用栈检查括号字符串是否合法：遇到左括号入栈，遇到右括号时，
栈顶必须是与之配对的左括号才出栈；最后栈空即合法。
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(s: str) -> bool:
    """Return True if all brackets in s are correctly matched and nested."""
    stack: list[str] = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() != PAIRS[ch]:
                return False
    return not stack


def main() -> None:
    for s in ["()", "()[]{}", "(]", "([)]", "{[]}", "((()))", ""]:
        print(f"{s!r}: {is_balanced(s)}")


if __name__ == "__main__":
    # 自测
    assert is_balanced("")
    assert is_balanced("()")
    assert is_balanced("()[]{}")
    assert is_balanced("{[]}")
    assert is_balanced("((()))")
    assert is_balanced("a(b[c]{d}e)f")
    assert not is_balanced("(]")
    assert not is_balanced("([)]")
    assert not is_balanced("(")
    assert not is_balanced(")")
    assert not is_balanced("((())")
    assert not is_balanced("())")
    main()
