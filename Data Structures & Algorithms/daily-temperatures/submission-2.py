class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [] # (temperature, index)
        res = {} # temperature : num_of_days

        for i, temperature in enumerate(temperatures):
            while stack and stack[-1][0] < temperature:
                old_temp, index = stack.pop()
                res[(old_temp, index)] = i - index
            
            stack.append((temperature, i))
        
        return [res.get((temperature, i), 0) for i, temperature in enumerate(temperatures)]