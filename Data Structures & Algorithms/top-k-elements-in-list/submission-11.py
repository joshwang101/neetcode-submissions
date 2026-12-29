class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = dict(Counter(nums))
        buckets = [[] for i in range(len(nums) + 1)]

        for num, frq in counts.items():
            buckets[frq].append(num)

        res = []

        for i in reversed(range(len(buckets))):
            for num in buckets[i]:
                res.append(num)

                if len(res) == k:
                    return res