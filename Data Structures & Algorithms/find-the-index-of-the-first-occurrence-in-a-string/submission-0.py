class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        h = len(haystack)
        n = len(needle)

        # Loop through haystack, stopping where needle can no longer fit
        for i in range(h - n + 1):
            # Check if the substring matches the needle
            if haystack[i : i + n] == needle:
                return i
                
        return -1