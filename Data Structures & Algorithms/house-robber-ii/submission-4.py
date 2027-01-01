class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
            
        def dfs(i, nums, memo):
            if i >= len(nums):
                return 0
            if i in memo:
                return memo[i]

            memo[i] = max(dfs(i + 1, nums, memo), dfs(i + 2, nums, memo) + nums[i])
            return memo[i]
        
        return max(dfs(0, nums[:-1], {}), dfs(1, nums, {}))