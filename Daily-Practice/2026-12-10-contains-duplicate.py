# Contains Duplicate (LeetCode 217, Easy)
# Date: 2026-12-10
# Return True if any value appears at least twice in the array.


def contains_duplicate(nums: list[int]) -> bool:
    """A set keeps only distinct values, so a size mismatch means a repeat."""
    return len(set(nums)) != len(nums)


if __name__ == "__main__":
    print(contains_duplicate([1, 2, 3, 1]))  # True
    print(contains_duplicate([1, 2, 3, 4]))  # False
    print(contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]))  # True
