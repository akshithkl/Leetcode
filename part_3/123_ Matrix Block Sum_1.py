class Solution:
    def matrixBlockSum(self, mat, k):
        m, n = len(mat), len(mat[0])

        # Step 1: build prefix sum matrix
        prefix = [[0]*(n+1) for _ in range(m+1)]

        for i in range(m):
             for j in range(n):
                prefix[i+1][j+1] = (
                    mat[i][j]
                    + prefix[i][j+1]
                    + prefix[i+1][j]
                    - prefix[i][j]
                )

        # Step 2: compute block sums
        ans = [[0]*n for _ in range(m)]

        for i in range(m):
            for j in range(n):
                r1 = max(0, i-k)
                c1 = max(0, j-k)
                r2 = min(m-1, i+k)
                c2 = min(n-1, j+k)

                ans[i][j] = (
                    prefix[r2+1][c2+1]
                    - prefix[r1][c2+1]
                    - prefix[r2+1][c1]
                    + prefix[r1][c1]
                )

        return ans


mat = [[1,2,3],[4,5,6],[7,8,9]]
k = 1
solution = Solution()
print(solution.matrixBlockSum(mat, k))

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Matrix Block Sum             |
# | **Array Type**       | 2D Array                     |
# | **Algorithm**        | Prefix Sum                   |
# | **Approach**         | Preprocessing + Range Query  |
# | **Technique**        | 2D Prefix Sum                |
# | **Time Complexity**  | O(m*n)                       |
# | **Space Complexity** | O(m*n)                       |
