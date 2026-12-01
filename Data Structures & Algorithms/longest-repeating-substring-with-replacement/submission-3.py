class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        l, r = 0, 0
        longest = 0
        maxf = 0
        
        while r < len(s):
            # store freq of each letter and the max freq
            count[s[r]] = 1 + count.get(s[r], 0)
            maxf = max(maxf, count[s[r]])

            # if max freq exceeds # of replacements, shrink the window
            while r - l + 1 - maxf > k:
                count[s[l]] -= 1
                l += 1

            longest = max(longest, r - l + 1)
            r += 1
            
        return longest