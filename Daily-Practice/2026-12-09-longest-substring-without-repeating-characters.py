# Longest Substring Without Repeating Characters (LeetCode 3, Medium)
# Date: 2026-12-09
# Find the length of the longest substring with all distinct characters.


def length_of_longest_substring(s: str) -> int:
    """Sliding window: expand the right end, shrink from the left on repeats."""
    seen: dict[str, int] = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in seen and seen[ch] >= left:
            left = seen[ch] + 1
        seen[ch] = right
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    print(length_of_longest_substring("abcabcbb"))  # 3
    print(length_of_longest_substring("bbbbb"))     # 1
    print(length_of_longest_substring("pwwkew"))    # 3
