class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        freq = {}
        pairs = 0
        for i in range(len(nums)):
            if nums[i] in freq:
                pairs += freq[nums[i]]
                freq[nums[i]] += 1
            else:
                freq[nums[i]] = 1
        
        return pairs

