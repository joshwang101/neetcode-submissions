class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = {}
        def dfs(i, j):
            if i == len(text1) or j == len(text2):
                return 0
            if (i, j) in memo:
                return memo[(i, j)]
            length = 1
            if text1[i] == text2[j]:
                length = 1 + dfs(i + 1, j + 1)
            else:
                length = max(dfs(i + 1, j), dfs(i, j + 1))
            memo[(i, j)] = length
            return memo[(i, j)]

        return dfs(0, 0)