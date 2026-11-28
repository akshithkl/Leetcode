class Solution:
    def numRookCaptures(self, board):
        # Find the rook
        for i in range(8):
            for j in range(8):
                if board[i][j] == 'R':
                    rook_row, rook_col = i, j

        count = 0

        # Four directions: up, down, left, right
        directions = [
            (-1, 0),  # up
            (1, 0),   # down
            (0, -1),  # left
            (0, 1)    # right
        ]

        for dr, dc in directions:
            r = rook_row + dr
            c = rook_col + dc

            while 0 <= r < 8 and 0 <= c < 8:
                if board[r][c] == 'B':
                    break

                if board[r][c] == 'p':
                    count += 1
                    break

                r += dr
                c += dc

        return count