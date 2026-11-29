# Rotate Array - LeetCode 189 (Medium)
# Date: 2026-11-29
# Rotate an array to the right by k steps, in-place, O(1) extra space.
# Approach: reverse the whole array, then reverse the first k
# elements and the remaining elements (three-reversal trick).

from typing import List


def rotate(nums: List[int], k: int) -> None:
    n = len(nums)
    if n <= 1:
        return
    k %= n

    def reverse(left: int, right: int) -> None:
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

    reverse(0, n - 1)
    reverse(0, k - 1)
    reverse(k, n - 1)


if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5, 6, 7]
    rotate(nums, 3)
    print(nums)  # [5, 6, 7, 1, 2, 3, 4]
