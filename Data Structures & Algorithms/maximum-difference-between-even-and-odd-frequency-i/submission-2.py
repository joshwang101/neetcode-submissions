class Solution:
    def maxDifference(self, s: str) -> int:
        counts = dict(Counter(s))

        max_odd = 0
        min_even = float('inf')

        for freq in counts.values():
            if freq % 2 == 0:
                if freq > 0:
                    min_even = min(min_even, freq)
            else:
                max_odd = max(max_odd, freq)
        
        print(max_odd)
        print(min_even)
        return max_odd - min_even