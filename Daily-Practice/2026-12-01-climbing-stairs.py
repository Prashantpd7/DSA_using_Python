# Daily Practice - 2026-12-01
# Problem: Climbing Stairs (LeetCode 70, Easy)
# Count distinct ways to climb n stairs taking 1 or 2 steps at a time.

def climb_stairs(n):
    if n <= 2:
        return n
    first, second = 1, 2
    for _ in range(3, n + 1):
        first, second = second, first + second
    return second


if __name__ == "__main__":
    print(climb_stairs(2))  # 2
    print(climb_stairs(3))  # 3
    print(climb_stairs(5))  # 8
