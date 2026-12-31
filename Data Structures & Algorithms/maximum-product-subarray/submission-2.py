class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        high = low = 1

        for num in nums:
            choices = (num, num * high, num * low)
            high, low = max(choices), min(choices)
            res = max(res, high)

        return res