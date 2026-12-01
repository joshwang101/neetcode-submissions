import heapq 

class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort()
        min_heap = []
        i = 0
        res = {}

        for query in sorted(queries):
            # adding valid intervals, sorted by interval size
            while i < len(intervals) and intervals[i][0] <= query:
                l, r = intervals[i]
                heapq.heappush(min_heap, (r - l + 1, r))
                i += 1
            # removing all invalid intervals
            while min_heap and min_heap[0][1] < query:
                heapq.heappop(min_heap)
            # find result
            if min_heap:
                res[query] = min_heap[0][0]
            else:
                res[query] = -1
        
        return [res[q] for q in queries]
