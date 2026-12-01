class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        runningSum = nums[0]
        maxSum = nums[0]

        for num in nums[1:]:
            if runningSum < 0: # we should start a new subarray
                runningSum = 0
    
            runningSum += num
            maxSum = max(maxSum, runningSum)
        
        return maxSum


