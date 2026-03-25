class Solution:
    def totalNQueens(self, n: int) -> int:
        from itertools import product
        
        def isValid(board):
            for r1 in range(n):
                for r2 in range(r1 + 1, n):
                    c1, c2 = board[r1], board[r2]
                    if c1 == c2 or abs(r1 - r2) == abs(c1 - c2):
                        return False
            return True

        def generateBoards():
            all_boards = product(range(n), repeat=n)
            count = 0
            for board in all_boards:
                if isValid(board):
                    count += 1
            return count

        return generateBoards()

n = 4
print(Solution().totalNQueens(n))

# | Aspect               | Brute Force                       | Your Code (Optimized Backtracking) |
# | -------------------- | --------------------------------- | ---------------------------------- |
# | **Technique**        | Try all placements, validate each | Backtracking with pruning          |
# | **Time Complexity**  | O(N^N × N)                        | O(N!)                              |
# | **Space Complexity** | O(N)                              | O(N)                               |
# | **Validation**       | After placing all queens          | While placing (early pruning)      |
