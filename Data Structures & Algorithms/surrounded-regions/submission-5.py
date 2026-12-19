class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        Run a BFS from every edge cell
        Keep track of cells visited
        Replace all unvisited cells with an 'X'
        """
        ROWS, COLS = len(board), len(board[0])
        visited = set()
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        q = deque()
        
        for r in range(ROWS):
            for c in range(COLS):
                if (r == 0 or r == ROWS - 1 or c == 0 or c == COLS - 1) and board[r][c] == "O":
                    q.append((r, c))

        while q:
            row, col = q.popleft()
            visited.add((row, col))

            for dr, dc in directions:
                nr, nc = row + dr, col + dc

                if nr < 0 or nc < 0 or nr >= ROWS or nc >= COLS or (nr, nc) in visited or board[nr][nc] == "X":
                    continue
                
                q.append((nr, nc))

        for r in range(ROWS):
            for c in range(COLS):
                if (r != 0 or r != ROWS - 1 or c != 0 or c != COLS - 1) and board[r][c] == "O" and (r, c) not in visited:
                    board[r][c] = "X"

