class Solution:
    def longestPalindrome(self, s: str) -> str:
        memo = {}
        def dfs(i, j):
            if i >= j:
                return True
            if (i, j) in memo:
                return memo[(i, j)]
            if s[i] != s[j]:
                return False
            memo[(i, j)] = dfs(i + 1, j - 1)
            return memo[(i, j)]
        
        res = ""
        n = len(s)
        for i in range(n):
            for j in range(i, n):
                if j - i + 1 > len(res) and dfs(i, j):
                    res = s[i:j+1]
        
        return res