# 2026-12-23 - Maximum Subarray (Kadane's algorithm)
# Find the contiguous subarray with the largest sum.

def max_subarray(nums):
    best = current = nums[0]
    for x in nums[1:]:
        current = max(x, current + x)
        best = max(best, current)
    return best

if __name__ == "__main__":
    print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
    print(max_subarray([1]))  # 1
    print(max_subarray([5, 4, -1, 7, 8]))  # 23
