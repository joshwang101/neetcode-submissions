class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        # building freq table
        for num in nums:
            if num not in freq.keys():
                freq[num] = 1    
            else:
                freq[num] += 1
            
        # creating buckets
        buckets = [[] for i in range(len(nums) + 1)]

        # adding numbers to buckets
        for num, count in freq.items():
            buckets[count].append(num)
        
        # showing frequencies backwards
        res = []
        count = len(buckets) - 1
        while (len(res) < k and count > 0):
            for num in buckets[count]:
                res.append(num)
                if len(res) >= k:
                    return res

            count -= 1
            

        
