# 2026-12-18 - Top K Frequent Elements (Medium, hash map + heap)
# Return the k most frequent elements.
from collections import Counter
import heapq

def top_k_frequent(nums, k):
    counts = Counter(nums)
    return [n for n, _ in heapq.nlargest(k, counts.items(), key=lambda x: x[1])]

if __name__ == "__main__":
    print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))
