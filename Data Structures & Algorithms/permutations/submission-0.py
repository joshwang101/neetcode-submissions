class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res, path = [], []
        used = [False] * len(nums)

        def dfs():
            if len(path) == len(nums):
                res.append(path[:])
                return
    
            for j in range(len(nums)):
                if used[j]:
                    continue
                path.append(nums[j])
                used[j] = True
                dfs()
                
                path.pop()
                used[j] = False
            
        dfs()
        return res