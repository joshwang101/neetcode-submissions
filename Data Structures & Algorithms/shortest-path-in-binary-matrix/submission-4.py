class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)
        q = deque()

        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]        
        q.append((0, 0, 1))

        if grid[0][0] == 1 or grid[n-1][n-1] == 1: return -1

        while q:
            r, c, length = q.popleft()
            
            if r == n - 1 and c == n - 1:
                return length
            
            for row_change, col_change in directions:
                new_row = r + row_change
                new_col = c + col_change

                if 0 <= new_row < n and 0 <= new_col < n and grid[new_row][new_col] == 0:
                    grid[new_row][new_col] = 1
                    q.append((new_row, new_col, length + 1))
                    
        return -1