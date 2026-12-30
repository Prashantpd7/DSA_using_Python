# Ransom Note (LeetCode 383, Easy)
# Date: 2026-12-30
# Return True if ransom_note can be built from the letters in magazine.


from collections import Counter


def can_construct(ransom_note: str, magazine: str) -> bool:
    """Count magazine letters, then spend them on the note."""
    available = Counter(magazine)
    for ch in ransom_note:
        if available[ch] == 0:
            return False
        available[ch] -= 1
    return True


if __name__ == "__main__":
    print(can_construct("a", "b"))     # False
    print(can_construct("aa", "ab"))   # False
    print(can_construct("aa", "aab"))  # True
