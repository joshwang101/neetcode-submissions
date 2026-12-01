# class Solution:
#     def leastInterval(self, tasks: List[str], n: int) -> int:
#         freq_map = dict(Counter(tasks))
#         {"A": 3, "B": 1, "C": 1} n = 2
#         """
#         A, B, C, A, idle, idle, A
#         2 other
#         (most frequent - 1) * n + most frequent
#         if other > (most frequent - 1) * n
#             add the extra time
#         """

        
from collections import Counter
 
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = Counter(tasks)
 
        max_freq = max(freq.values())
        count_max = sum(1 for f in freq.values() if f == max_freq)
 
        return max(len(tasks), (max_freq - 1) * (n) + max_freq + count_max - 1)






