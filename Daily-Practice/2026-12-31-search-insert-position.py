# Date: 2026-12-31
# Problem: Search Insert Position (LeetCode 35, Easy)
# Binary search for target or its insertion index. Time O(log n), Space O(1).

from typing import List


class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid
        return lo
