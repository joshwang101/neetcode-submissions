class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = res = maxf = 0
        counts = {}

        for r in range(len(s)):
            counts[s[r]] = 1 + counts.get(s[r], 0)

            while (r - l + 1) > k + max(counts.values()):
                counts[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        
        return res