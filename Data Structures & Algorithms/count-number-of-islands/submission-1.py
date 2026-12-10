class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        islands = 0

        def bfs(r, c):
            q = deque()
            grid[r][c] = "0"
            q.append((r, c))
            while q:
                (r, c) = q.popleft()

                for x, y in directions:
                    new_r, new_c = r + x, c + y

                    if new_r < 0 or new_c < 0 or new_r >= ROWS or new_c >= COLS or grid[new_r][new_c] == "0":
                        continue
                    
                    q.append((new_r, new_c))
                    grid[new_r][new_c] = "0"

            
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    bfs(r, c)
                    islands += 1

        return islands
        

        