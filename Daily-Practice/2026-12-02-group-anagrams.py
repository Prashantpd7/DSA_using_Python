# Daily Practice - 2026-12-02
# Problem: Group Anagrams (LeetCode 49, Medium)
# Group strings that are anagrams of each other.

from collections import defaultdict


def group_anagrams(strs):
    groups = defaultdict(list)
    for s in strs:
        key = tuple(sorted(s))
        groups[key].append(s)
    return list(groups.values())


if __name__ == "__main__":
    print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
    # [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']] (order may vary)
    print(group_anagrams([""]))       # [['']]
    print(group_anagrams(["a"]))      # [['a']]
