class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        maxArea = 0
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        def bfs(r, c):
            q = deque()
            q.append((r, c))
            grid[r][c] = 0 # visited cell
            area = 1

            while q:
                cur_r, cur_c = q.popleft()

                for change_r, change_c in directions:
                    nr = cur_r + change_r
                    nc = cur_c + change_c

                    if nr < 0 or nc < 0 or nr >= ROWS or nc >= COLS or grid[nr][nc] == 0:
                        continue
                    
                    q.append((nr, nc))
                    grid[nr][nc] = 0
                    area += 1
            
            return area
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    maxArea = max(maxArea, bfs(r, c))

        return maxArea
