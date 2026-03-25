class Solution:
    def matrixBlockSum(self, mat, k):
        m, n = len(mat), len(mat[0])
        ans = [[0]*n for _ in range(m)]

        for i in range(m):
            for j in range(n):

                total = 0

                # block boundaries
                for r in range(max(0, i-k), min(m, i+k+1)):
                    for c in range(max(0, j-k), min(n, j+k+1)):
                        total += mat[r][c]

                ans[i][j] = total

        return ans

mat = [[1,2,3],[4,5,6],[7,8,9]]
k = 1
solution = Solution()
print(solution.matrixBlockSum(mat, k))

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Matrix Block Sum             |
# | **Array Type**       | 2D Array                     |
# | **Algorithm**        | Brute Force                  |
# | **Approach**         | Nested Loops                 |
# | **Time Complexity**  | O(m*n*k^2)                   |
# | **Space Complexity** | O(m*n)                       |
