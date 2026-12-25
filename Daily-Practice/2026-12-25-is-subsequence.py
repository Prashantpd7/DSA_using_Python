"""2026-12-25 - Is Subsequence (LeetCode 392)
Two pointers: walk t once, advance s on match.
"""


def is_subsequence(s, t):
    i = 0
    for ch in t:
        if i < len(s) and s[i] == ch:
            i += 1
    return i == len(s)


if __name__ == "__main__":
    assert is_subsequence("abc", "ahbgdc")
    assert not is_subsequence("axc", "ahbgdc")
    print("OK")
