class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        freq = {}
        good = 0
        
        for num in nums:
            if num in freq:
                good += freq[num]
                freq[num] += 1
            else:
                freq[num] = 1
            
        return good