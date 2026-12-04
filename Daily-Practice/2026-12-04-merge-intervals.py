# Daily Practice - 2026-12-04
# Problem: Merge Intervals (LeetCode 56, Medium)
# Merge all overlapping intervals into disjoint ones.

def merge(intervals):
    intervals.sort(key=lambda x: x[0])
    merged = []
    for start, end in intervals:
        if not merged or start > merged[-1][1]:
            merged.append([start, end])
        else:
            merged[-1][1] = max(merged[-1][1], end)
    return merged


if __name__ == "__main__":
    print(merge([[1, 3], [2, 6], [8, 10], [15, 18]]))
    # [[1, 6], [8, 10], [15, 18]]
    print(merge([[1, 4], [4, 5]]))  # [[1, 5]]
