from typing import List

class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:

        memo = {}   # (row, col) -> minimum path sum

        def dfs(r, c):

            # base case (last row)
            if r == len(triangle) - 1:
                return triangle[r][c]

            # already computed
            if (r, c) in memo:
                return memo[(r, c)]

            # recursive calculation
            down = dfs(r + 1, c)
            diag = dfs(r + 1, c + 1)

            memo[(r, c)] = triangle[r][c] + min(down, diag)
            return memo[(r, c)]

        return dfs(0, 0)

triangle = [[2],[3,4],[6,5,7],[4,1,8,3]]
s = Solution()
print(s.minimumTotal(triangle))