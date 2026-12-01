class Solution:
    def solve(self, board: List[List[str]]) -> None:
        # run a bfs from every border cell, given it is an O
        # for all those paths and nodes, add them to a safe set
        # map over everything not in the safe set as a X


        ROWS, COLS = len(board), len(board[0])
        safe_set = set()
        q = deque()

        # add all borders that are O
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O" and (r == ROWS - 1 or r == 0 or c == COLS - 1 or c == 0):
                    q.append([r, c])
                    safe_set.add((r, c))

        print(q)
        # bfs
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        while q:
            for _ in range(len(q)):
                print(q)
                r, c = q.popleft()
                current_cell = board[r][c]

                for row_change, col_change in directions:
                    new_row = r + row_change
                    new_col = c + col_change

                    if 0 <= new_row < ROWS and 0 <= new_col < COLS and board[new_row][new_col] == "O" and (new_row, new_col) not in safe_set:
                        q.append([new_row, new_col])
                        safe_set.add((new_row, new_col))
          
        print(safe_set)

        # capture region
        for r in range(ROWS):
            for c in range(COLS):
                if (r, c) not in safe_set:
                    board[r][c] = "X"







