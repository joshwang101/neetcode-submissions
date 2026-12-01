class Solution:
    def rob(self, nums: List[int]) -> int:
        # first house and the last house are neighbors
        # after robbing, i + 2 and you cannot rob the index -1
        # so the question is: how can you track if you've robbed index 0 and to remember not to rob index -1
        if len(nums) == 1:
            return nums[0]

        def rob_linear(nums):
            cache = [-1] * len(nums)

            def dfs(i):
                if i >= len(nums): 
                    return 0
                
                if cache[i] != -1:
                    return cache[i]

                cache[i] = max(nums[i] + dfs(i + 2), dfs(i + 1))

                return cache[i]
            
            return dfs(0)
        
        return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))
