class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        result = []

        for i, interval in enumerate(intervals):
            start = interval[0]
            end = interval[1]
            start_new = newInterval[0]
            end_new = newInterval[1]

            if end_new < start: # before current interval
                result.append(newInterval)
                result += intervals[i:]
                return result
            elif start_new > end: # after current interval
                result.append(interval)
            else: # interval is overlapping
                newInterval[0] = min(newInterval[0], start)
                newInterval[1] = max(newInterval[1], end)
        
        result.append(newInterval)
        return result

        