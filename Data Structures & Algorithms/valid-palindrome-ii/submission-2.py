class Solution:
    def validPalindrome(self, s: str) -> bool:

        def isValidPalindrome(s: str):
            l, r = 0, len(s) - 1
            while l < r:
                if s[l] != s[r]:
                    return False
                else:
                    l += 1
                    r -= 1
        
            return True

        l, r = 0, len(s) - 1

        while l < r:
            if s[l] != s[r]:
                return isValidPalindrome(s[:l] + s[l+1:]) or isValidPalindrome(s[:r] + s[r+1:])

            l += 1
            r -= 1

        return True
