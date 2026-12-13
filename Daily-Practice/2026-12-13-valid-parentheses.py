# Valid Parentheses (LeetCode 20, Easy)
# Date: 2026-12-13
# Check that every opening bracket is closed by the matching bracket,
# in the correct order.


def is_valid(s: str) -> bool:
    """Push opening brackets on a stack; each closing bracket must
    match the most recent opening one."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif not stack or stack.pop() != pairs[ch]:
            return False
    return not stack


if __name__ == "__main__":
    print(is_valid("()[]{}"))  # True
    print(is_valid("(]"))      # False
    print(is_valid("([)]"))    # False
    print(is_valid("{[]}"))    # True
