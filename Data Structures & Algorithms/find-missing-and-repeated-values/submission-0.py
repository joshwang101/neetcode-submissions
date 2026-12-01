class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        seen = set()
        res = [0, 0]

        for r in range(len(grid)):
            for c in range(len(grid)):
                if grid[r][c] in seen:
                    res[0] = grid[r][c]
                else:
                    seen.add(grid[r][c])

        for num in range(1, len(grid) * len(grid) + 1):
            if num not in seen:
                res[1] = num
                return res 

        