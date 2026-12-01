class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = dict()
        for num in nums:
            if num in d.keys():
                d[num] += 1
            else:
                d[num] = 1
        
        buckets = [[] for i in range(len(nums)+1)]
        
        
        # the index is the frequency and the buckets are the numbers
        for num, freq in d.items():
            buckets[freq].append(num)
        print(buckets)

        res = []
        for i in range(len(nums), 0, -1):
            # For each frequency 'i', iterate through all numbers in that bucket.
            for num in buckets[i]:
                res.append(num)
                # If we have collected 'k' elements, we are done.
                if len(res) == k:
                    return res
        
        return res # In case k is larger than the total number of unique elements
                   # (e.g., k=5 but only 3 unique numbers), return all unique numbers found.
