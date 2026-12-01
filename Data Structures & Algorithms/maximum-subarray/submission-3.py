class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        runningSum = nums[0]
        maxSum = nums[0]
        l, r = 0, 1

        while r < len(nums):
            if runningSum < 0: # we should start a new subarray
                l = r
                runningSum = nums[r]
            else: # we should continue to add a new element
                runningSum += nums[r]
            
            r += 1
            
            # update result
            maxSum = max(maxSum, runningSum)
        
        return maxSum


