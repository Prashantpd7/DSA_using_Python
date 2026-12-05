# Daily Practice - 2026-12-05
# Problem: Valid Parentheses (LeetCode 20, Easy)
# Check whether a string of brackets is valid (every opener closed
# in the correct order).

def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif not stack or stack.pop() != pairs[ch]:
            return False
    return not stack


if __name__ == "__main__":
    print(is_valid("()"))        # True
    print(is_valid("()[]{}"))    # True
    print(is_valid("(]"))        # False
    print(is_valid("([)]"))      # False
    print(is_valid("{[]}"))      # True
