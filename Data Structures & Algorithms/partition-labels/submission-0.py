class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last = {c: i for i, c in enumerate(s)}  # last index of each char

        res = []
        end = 0
        size = 0

        for i in range(len(s)):
            end = max(end, last[s[i]])
            size += 1

            if i == end:
                res.append(size)
                size = 0
                end = last[s[i]]

        return res