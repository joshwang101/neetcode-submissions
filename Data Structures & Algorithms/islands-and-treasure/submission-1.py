class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        INF = 2147483647

        q = deque()
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append((r,c))

        distance = 1
        while q:
            for _ in range(len(q)):
                row, col = q.popleft()

                for r_change, c_change in directions:
                    nr = row + r_change
                    nc = col + c_change

                    if nr < 0 or nc < 0 or nr >= ROWS or nc >= COLS or grid[nr][nc] != INF:
                        continue

                    grid[nr][nc] = distance # fill cell with distance
                    q.append((nr, nc))

            distance += 1


                    
