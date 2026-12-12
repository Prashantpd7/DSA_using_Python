# Move Zeroes (LeetCode 283, Easy)
# Date: 2026-12-11
# Move all zeroes to the end, keeping the order of non-zero elements.


def move_zeroes(nums: list[int]) -> None:
    """Two pointers: write non-zeroes forward, fill the rest with zeroes."""
    write = 0
    for num in nums:
        if num != 0:
            nums[write] = num
            write += 1
    for i in range(write, len(nums)):
        nums[i] = 0


if __name__ == "__main__":
    a = [0, 1, 0, 3, 12]
    move_zeroes(a)
    print(a)  # [1, 3, 12, 0, 0]
    b = [0]
    move_zeroes(b)
    print(b)  # [0]
    c = [1, 2, 3]
    move_zeroes(c)
    print(c)  # [1, 2, 3]
