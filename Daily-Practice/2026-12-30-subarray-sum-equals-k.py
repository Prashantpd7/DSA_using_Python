# Subarray Sum Equals K (LeetCode 560, Medium)
# Date: 2026-12-30
# Count contiguous subarrays whose sum equals k.


def subarray_sum(nums: list[int], k: int) -> int:
    """Prefix sums: a subarray sums to k when two prefix sums differ by k."""
    counts = {0: 1}
    prefix = 0
    total = 0
    for num in nums:
        prefix += num
        total += counts.get(prefix - k, 0)
        counts[prefix] = counts.get(prefix, 0) + 1
    return total


if __name__ == "__main__":
    print(subarray_sum([1, 1, 1], 2))  # 2
    print(subarray_sum([1, 2, 3], 3))  # 2
