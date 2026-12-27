import heapq
from collections import Counter


class Solution:
    def reorganizeString(self, s: str) -> str:
        freq = dict(Counter(s))
        most = max(freq.values())
        if most > len(s) - most + 1:
            return ""

        max_heap = [(-count, c) for c, count in freq.items()]
        heapq.heapify(max_heap)
        res = []

        while len(max_heap) > 1:
            max_cnt, max_c = heapq.heappop(max_heap)
            next_cnt, next_c = heapq.heappop(max_heap)

            res.append(max_c)
            res.append(next_c)

            if max_cnt + 1 < 0:
                heapq.heappush(max_heap, (max_cnt + 1, max_c))
            if next_cnt + 1 < 0:
                heapq.heappush(max_heap, (next_cnt + 1, next_c))

        if max_heap:
            cnt, c = heapq.heappop(max_heap)
            res.append(c)

        return "".join(res)
