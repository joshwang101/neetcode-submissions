class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res = [intervals[0]]

        for i in range(len(intervals)):
            start, end = intervals[i]
            cur_start, cur_end = res[-1]
            
            if start <= cur_end: # merge
                res[-1][1] = max(end, cur_end)
            else: # add new interval
                res.append(intervals[i])
            
        return res




        
