class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        visited = set()
        res = 0

        while r < len(s):
            while s[r] in visited:
                visited.remove(s[l])
                l += 1

            window = r - l + 1
            res = max(res, window)

            visited.add(s[r])
            r += 1

        return res


