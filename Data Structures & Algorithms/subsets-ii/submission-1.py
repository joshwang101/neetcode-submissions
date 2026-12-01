class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []
        nums.sort()

        def dfs(i):
            if i == len(nums):
                res.append(subset[:])
                return

            # add the number
            subset.append(nums[i])
            dfs(i + 1)
            
            # undo the addition
            subset.pop()

            # check that the next exclusion isn't a duplicate
            while i + 1 < len(nums) and nums[i + 1] == nums[i]:
                i += 1

            # don't add the number
            dfs(i + 1)

        dfs(0)
        return res