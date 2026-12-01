class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest = 0
        charSet = set(s)

        for c in charSet:
            count = 0
            l = 0
            for r in range(len(s)):
                sub = s[l:r+1]
                print(sub)
                if s[r] != c:
                    count += 1

                while count > k:
                    if s[l] != c:
                        count -= 1
                    l += 1
                    sub = s[l:r+1]
                    
                longest = max(longest, len(sub))
        return longest
