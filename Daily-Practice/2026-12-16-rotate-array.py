# Date: 2026-12-16
# Problem: Rotate Array
# Approach: reverse whole array, then reverse each part.

def rotate(nums: list[int], k: int) -> list[int]:
    n = len(nums)
    if n == 0:
        return nums
    k %= n
    def reverse(lo: int, hi: int) -> None:
        while lo < hi:
            nums[lo], nums[hi] = nums[hi], nums[lo]
            lo += 1
            hi -= 1
    reverse(0, n - 1)
    reverse(0, k - 1)
    reverse(k, n - 1)
    return nums


if __name__ == '__main__':
    assert rotate([1, 2, 3, 4, 5, 6, 7], 3) == [5, 6, 7, 1, 2, 3, 4]
    assert rotate([-1, -100, 3, 99], 2) == [3, 99, -1, -100]
    print('All tests passed')
