class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dictionary = dict()

        for i, num in enumerate(nums):
            complement = target - num
            if complement in dictionary:
                return [dictionary[complement], i]
            else:
                dictionary[num] = i