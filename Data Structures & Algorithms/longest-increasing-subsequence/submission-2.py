class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        cache = {}

        def dfs(i, j):
            if i == len(nums): return 0
            if (i, j) in cache: return cache[(i, j)]
            res = 0

            if j == -1 or nums[j] < nums[i]: # if it is increasing, take it
                res = 1 + dfs(i + 1, i)
                cache[(i, j)] = res

            # skip choice
            res = max(res, dfs(i + 1, j))
            cache[(i, j)] = res

            return res

        return dfs(0, -1)


