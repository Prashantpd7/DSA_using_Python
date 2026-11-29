# Contains Duplicate - LeetCode 217 (Easy)
# Date: 2026-11-29
# Return True if any value appears at least twice in the array.
# Approach: track seen values in a hash set, O(n) time and space.

from typing import List


def contains_duplicate(nums: List[int]) -> bool:
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False


if __name__ == "__main__":
    print(contains_duplicate([1, 2, 3, 1]))  # True
    print(contains_duplicate([1, 2, 3, 4]))  # False
