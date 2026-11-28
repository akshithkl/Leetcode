from typing import List

class Solution:
    def spiralOrder(self, matrix) -> List[int]:
        res = []

        top = 0
        bottom = len(matrix) - 1
        left = 0
        right = len(matrix[0]) - 1

        while top <= bottom and left <= right:

            # Left -> Right
            for c in range(left, right + 1):
                res.append(matrix[top][c])
            top += 1

            # Top -> Bottom
            for r in range(top, bottom + 1):
                res.append(matrix[r][right])
            right -= 1

            # Right -> Left
            if top <= bottom:
                for c in range(right, left - 1, -1):
                    res.append(matrix[bottom][c])
                bottom -= 1

            # Bottom -> Top
            if left <= right:
                for r in range(bottom, top - 1, -1):
                    res.append(matrix[r][left])
                left += 1

        return res

matrix = [[1,2,3],[4,5,6],[7,8,9]]
solution = Solution()
print(solution.spiralOrder(matrix))  # Output: [1,2,3,6,9,8,7,4,5]