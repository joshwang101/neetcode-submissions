class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []

        def recurse(index):
            if index == len(nums):
                res.append(subset[:])
                return
            
            # add number
            subset.append(nums[index])
            recurse(index + 1)

            # remove number
            subset.pop()
            recurse(index + 1)
        
        recurse(0)
        return res




