class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        pacific = set()
        atlantic = set()
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        
        def bfs(r, c, visited):
            if (r, c) in visited:
                return

            q = deque()
            q.append((r, c))
            visited.add((r, c))

            while q:
                row, col = q.popleft()
                
                for dr, dc in directions:
                    nr = row + dr
                    nc = col + dc
                
                    if (nr < 0 or nc < 0 or nr >= ROWS or nc >= COLS or 
                       heights[nr][nc] < heights[row][col] or
                       (nr, nc) in visited):
                        continue
                    
                    q.append((nr, nc))
                    visited.add((nr, nc))

        for c in range(COLS):
            bfs(0, c, pacific)
            bfs(ROWS - 1, c, atlantic)
        for r in range(ROWS):
            bfs(r, 0, pacific)
            bfs(r, COLS - 1, atlantic)

        return [[r, c] for (r, c) in pacific & atlantic]