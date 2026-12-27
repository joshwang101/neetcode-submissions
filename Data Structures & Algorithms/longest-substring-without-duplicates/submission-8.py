class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0

        l, r = 0, 1
        res = 1
        substring = {s[l]}

        while r < len(s):
            while s[r] in substring:
                substring.remove(s[l])
                l += 1

            substring.add(s[r])
            res = max(res, len(substring))
            r += 1

        return res
