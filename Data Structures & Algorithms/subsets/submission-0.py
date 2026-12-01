class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []

        def dfs(i):

            if i == len(nums):
                res.append(subset[:])
                return

            # don't add the number
            dfs(i + 1)
            
            # add the number
            subset.append(nums[i])

            dfs(i + 1)

            popped = subset.pop()

        dfs(0)
        return res