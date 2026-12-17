# 2026-12-17 - Climbing Stairs (Easy)
# Dynamic programming with two variables, O(n) time, O(1) space.

def climb_stairs(n):
    prev, curr = 1, 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr


if __name__ == "__main__":
    print(climb_stairs(5))  # 8
