# Binary Search (LeetCode 704, Easy)
# Date: 2026-12-10
# Find the index of target in a sorted array, or -1 if it is absent.


def search(nums: list[int], target: int) -> int:
    """Halve the search range each step until target is found or ruled out."""
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


if __name__ == "__main__":
    print(search([-1, 0, 3, 5, 9, 12], 9))   # 4
    print(search([-1, 0, 3, 5, 9, 12], 2))   # -1
    print(search([5], 5))                    # 0
