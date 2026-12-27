from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [1] * n
        prefix = 1
        for i in range(n):
            ans[i] = prefix
            prefix *= nums[i]
        suffix = 1
        for i in reversed(range(n)):  # times product of everything right of i
            ans[i] *= suffix
            suffix *= nums[i]
        return ans
