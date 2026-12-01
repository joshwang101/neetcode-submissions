class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []

        for i, temperature in enumerate(temperatures):
            while stack and stack[-1][0] < temperature:
                pair = stack.pop()
                result[pair[1]] = i - pair[1]
            stack.append([temperature, i])
            print(stack)
        return result