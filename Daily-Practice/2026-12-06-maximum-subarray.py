# Daily Practice - 2026-12-06
# Problem: Maximum Subarray (LeetCode 53, Medium)
# Find the contiguous subarray with the largest sum (Kadane's algorithm).

def max_subarray(nums):
    best = curr = nums[0]
    for n in nums[1:]:
        curr = max(n, curr + n)
        best = max(best, curr)
    return best


if __name__ == "__main__":
    print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
    print(max_subarray([1]))                              # 1
    print(max_subarray([5, 4, -1, 7, 8]))                 # 23
