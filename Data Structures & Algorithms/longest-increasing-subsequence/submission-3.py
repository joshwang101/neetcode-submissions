class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo = {}

        def dfs(i):
            if i in memo:
                return memo[i]
            if i == len(nums) - 1:
                return 1

            best = 1
            for j in range(i + 1, len(nums)):
                if nums[i] < nums[j]:
                    # pick the number
                    best = max(best, dfs(j) + 1)

            memo[i] = best
            return best

        return max(dfs(i) for i in range(len(nums)))