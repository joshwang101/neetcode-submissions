class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        rotten = 2

        queue = deque()
        minutes = 0
        fresh = 0

        # find all rotten fruits and add to the queue, and keep track of all the fresh fruits
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == rotten:
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1
        
        # do a BFS over each rotten fruit, rottening the neighbors in each pass (level)
        directions = ([0, 1], [0, -1], [1, 0], [-1, 0])
        while queue and fresh > 0:
            for _ in range(len(queue)):
                r, c = queue.popleft()

                for row_change, col_change in directions:
                    new_row = r + row_change
                    new_col = c + col_change
                    
                    # if next to fresh fruit, rotten that fruit and append its neighbors
                    if new_row in range(len(grid)) and new_col in range(len(grid[0])) and grid[new_row][new_col] == 1:
                        grid[new_row][new_col] = 2
                        fresh -= 1
                        queue.append((new_row, new_col))
            
            minutes += 1
        
        return minutes if fresh == 0 else -1