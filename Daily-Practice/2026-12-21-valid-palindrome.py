# Valid Palindrome (LeetCode 125, Easy)
# Date: 2026-12-21
# Check a string reads the same forwards and backwards,
# ignoring non-alphanumeric characters and case.


def is_palindrome(s: str) -> bool:
    """Two pointers moving in from both ends."""
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True


if __name__ == "__main__":
    print(is_palindrome("A man, a plan, a canal: Panama"))  # True
    print(is_palindrome("race a car"))                      # False
    print(is_palindrome(" "))                               # True
