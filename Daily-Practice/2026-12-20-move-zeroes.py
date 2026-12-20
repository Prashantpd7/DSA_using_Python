# 2026-12-20 - Move Zeroes (Easy)
# Move all zeroes to the end while keeping the order of non-zero elements.

def move_zeroes(nums):
    write = 0
    for value in nums:
        if value != 0:
            nums[write] = value
            write += 1
    while write < len(nums):
        nums[write] = 0
        write += 1
    return nums


if __name__ == "__main__":
    print(move_zeroes([0, 1, 0, 3, 12]))  # [1, 3, 12, 0, 0]
