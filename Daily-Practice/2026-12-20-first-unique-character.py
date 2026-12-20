# 2026-12-20 - First Unique Character in a String (Easy)
# Return the index of the first non-repeating character, or -1.

from collections import Counter


def first_uniq_char(s):
    counts = Counter(s)
    for index, char in enumerate(s):
        if counts[char] == 1:
            return index
    return -1


if __name__ == "__main__":
    print(first_uniq_char("leetcode"))  # 0
    print(first_uniq_char("aabb"))  # -1
