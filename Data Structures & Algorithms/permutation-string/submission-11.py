class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        counts_1 = dict(Counter(s1))
        counts_2 = {}
        l = 0
        for r in range(len(s2)):
            counts_2[s2[r]] = counts_2.get(s2[r], 0) + 1

            if r - l + 1 > len(s1):
                counts_2[s2[l]] -= 1
                if counts_2[s2[l]] == 0:
                    del counts_2[s2[l]]
                l += 1

            if counts_1 == counts_2:
                return True
            
        return False