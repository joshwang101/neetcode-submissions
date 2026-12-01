class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1] * len(nums)
        left = [1] * len(nums)
        right = [1] * len(nums)

        for i in range(1, len(nums)):
            left[i] = left[i - 1] * nums[i - 1]
        n = len(nums)
        for i in range(2, n+1):
            right[n - i] = right[n - i + 1] * nums[n - i + 1]

        print(left)
        print(right)

        for i in range(len(nums)):
            output[i] = left[i] * right[i] 
        return output

