class Solution:
    def countSubstrings(self, s: str) -> int:
        
        def expand(s, left, right):
            palindromes = 0
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
                palindromes += 1
            
            return palindromes
        
        total = 0
        for i in range(len(s)):
            total += expand(s, i, i)
            total += expand(s, i, i+1)
        
        return total