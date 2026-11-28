class Solution:
    def solve(self, board) -> None:

        m = len(board)
        n = len(board[0])

        def dfs(r, c):

            if (
                r < 0 or c < 0 or
                r >= m or c >= n or
                board[r][c] != "O"
            ):
                return

            board[r][c] = "T"

            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        # First row and last row
        for c in range(n):
            if board[0][c] == "O":
                dfs(0, c)

            if board[m - 1][c] == "O":
                dfs(m - 1, c)

        # First column and last column
        for r in range(m):
            if board[r][0] == "O":
                dfs(r, 0)

            if board[r][n - 1] == "O":
                dfs(r, n - 1)

        # Convert surrounded O -> X
        # Restore T -> O
        for r in range(m):
            for c in range(n):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "T":
                    board[r][c] = "O"


board = [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]

solution = Solution()
solution.solve(board)
print(board)  # Output: [["X","X","X","X"],["X","X","X","X"],["X","X","X","X"],["X","O","X","X"]]