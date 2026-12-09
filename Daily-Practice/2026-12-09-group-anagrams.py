# Group Anagrams (LeetCode 49, Medium)
# Date: 2026-12-09
# Group strings that are anagrams of each other.


from collections import defaultdict


def group_anagrams(strs: list[str]) -> list[list[str]]:
    """Use the sorted form of each word as its group key."""
    groups: dict[str, list[str]] = defaultdict(list)
    for word in strs:
        groups["".join(sorted(word))].append(word)
    return list(groups.values())


if __name__ == "__main__":
    print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
    # [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']] (order may vary)
    print(group_anagrams([""]))       # [['']]
    print(group_anagrams(["a"]))      # [['a']]
