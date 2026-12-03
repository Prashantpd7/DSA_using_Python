# Longest Substring Without Repeating Characters - LeetCode 3 (Medium)
# Date: 2026-12-03
# Problem: Given a string s, find the length of the longest substring
# without repeating characters.

def length_of_longest_substring(s: str) -> int:
    seen = {}
    left = 0
    longest = 0
    for right, ch in enumerate(s):
        if ch in seen and seen[ch] >= left:
            left = seen[ch] + 1
        seen[ch] = right
        longest = max(longest, right - left + 1)
    return longest


if __name__ == "__main__":
    print(length_of_longest_substring("abcabcbb"))  # 3
    print(length_of_longest_substring("bbbbb"))     # 1
    print(length_of_longest_substring("pwwkew"))    # 3
    print(length_of_longest_substring(""))          # 0
