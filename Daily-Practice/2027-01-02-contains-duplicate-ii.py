# 2027-01-02 - Contains Duplicate II (Easy)
# Hash map of last index for each value.

def contains_nearby_duplicate(nums, k):
    last = {}
    for i, x in enumerate(nums):
        if x in last and i - last[x] <= k:
            return True
        last[x] = i
    return False

if __name__ == "__main__":
    assert contains_nearby_duplicate([1, 2, 3, 1], 3)
    assert not contains_nearby_duplicate([1, 2, 3, 1, 2, 3], 2)
