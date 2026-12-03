# Valid Parentheses - LeetCode 20 (Easy)
# Date: 2026-12-03
# Problem: Given a string s containing just the characters '(', ')', '{', '}', '[' and ']',
# determine if the input string is valid. An input string is valid if open brackets are
# closed by the same type of brackets and in the correct order.

def is_valid(s: str) -> bool:
    pairs = {')': '(', '}': '{', ']': '['}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack


if __name__ == "__main__":
    print(is_valid("()"))        # True
    print(is_valid("()[]{}"))    # True
    print(is_valid("(]"))        # False
    print(is_valid("([)]"))      # False
    print(is_valid("{[]}"))      # True
