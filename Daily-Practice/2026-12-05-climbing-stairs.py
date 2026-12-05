# Daily Practice - 2026-12-05
# Problem: Climbing Stairs (LeetCode 70, Easy)
# Count distinct ways to climb n stairs taking 1 or 2 steps at a time.

def climb_stairs(n):
    if n <= 2:
        return n
    prev, curr = 1, 2
    for _ in range(3, n + 1):
        prev, curr = curr, prev + curr
    return curr


if __name__ == "__main__":
    print(climb_stairs(2))  # 2
    print(climb_stairs(3))  # 3
    print(climb_stairs(5))  # 8
