# Min Stack (LeetCode 155, Medium)
# Date: 2026-12-08
# A stack that supports push, pop, top and getMin in O(1) time.


class MinStack:
    """Stack with O(1) retrieval of the minimum element."""

    def __init__(self) -> None:
        self._stack: list[tuple[int, int]] = []  # (value, min so far)

    def push(self, val: int) -> None:
        current_min = val if not self._stack else min(val, self._stack[-1][1])
        self._stack.append((val, current_min))

    def pop(self) -> None:
        self._stack.pop()

    def top(self) -> int:
        return self._stack[-1][0]

    def getMin(self) -> int:
        return self._stack[-1][1]


if __name__ == "__main__":
    s = MinStack()
    s.push(-2)
    s.push(0)
    s.push(-3)
    print(s.getMin())  # -3
    s.pop()
    print(s.top())     # 0
    print(s.getMin())  # -2
