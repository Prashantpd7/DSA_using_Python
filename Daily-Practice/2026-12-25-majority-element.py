"""2026-12-25 - Majority Element (LeetCode 169)
Boyer-Moore voting: keep a candidate and a counter.
"""


def majority_element(nums):
    candidate = None
    count = 0
    for n in nums:
        if count == 0:
            candidate = n
        count += 1 if n == candidate else -1
    return candidate


if __name__ == "__main__":
    assert majority_element([3, 2, 3]) == 3
    assert majority_element([2, 2, 1, 1, 1, 2, 2]) == 2
    print("OK")
