from typing import List
from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for s in strs:
            counts = [0] * 26
            for letter in s:
                counts[ord(letter) - ord("a")] += 1
            groups[tuple(counts)].append(s)

        res = []
        for group in groups.values():
            res.append(group)

        return res
