from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647
        num_rows, num_cols = len(grid), len(grid[0])
        queue = deque()

        for row in range(num_rows):
            for col in range(num_cols):
                if grid[row][col] == 0:
                    queue.append((row, col))

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while queue:
            current_row, current_col = queue.popleft()

            for row_offset, col_offset in directions:
                next_row = current_row + row_offset
                next_col = current_col + col_offset

                if (
                    0 <= next_row < num_rows
                    and 0 <= next_col < num_cols
                    and grid[next_row][next_col] == INF
                ):
                    grid[next_row][next_col] = grid[current_row][current_col] + 1
                    queue.append((next_row, next_col))