class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        seen = set()
        pairs = 0

        for i in range(len(nums)):
            for j in range(i, len(nums)):
                if i < j and nums[i] == nums[j]:
                    pairs += 1

        return pairs