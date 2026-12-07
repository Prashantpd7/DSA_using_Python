# Valid Anagram (LeetCode 242, Easy)
# Date: 2026-12-07
# Check whether two strings are anagrams of each other.

from collections import Counter


def is_anagram(s: str, t: str) -> bool:
    """Return True if t is an anagram of s, else False."""
    if len(s) != len(t):
        return False
    return Counter(s) == Counter(t)


if __name__ == "__main__":
    print(is_anagram("anagram", "nagaram"))  # True
    print(is_anagram("rat", "car"))          # False
    print(is_anagram("listen", "silent"))    # True
