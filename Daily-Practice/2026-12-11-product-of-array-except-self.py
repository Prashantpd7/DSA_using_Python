# Product of Array Except Self (LeetCode 238, Medium)
# Date: 2026-12-11
# For each index, the product of all other elements, without division.


def product_except_self(nums: list[int]) -> list[int]:
    """Prefix products left-to-right, then fold in suffix products."""
    n = len(nums)
    out = [1] * n
    prefix = 1
    for i in range(n):
        out[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(n - 1, -1, -1):
        out[i] *= suffix
        suffix *= nums[i]
    return out


if __name__ == "__main__":
    print(product_except_self([1, 2, 3, 4]))  # [24, 12, 8, 6]
    print(product_except_self([-1, 1, 0, -3, 3]))  # [0, 0, 9, 0, 0]
    print(product_except_self([2, 2]))  # [2, 2]
