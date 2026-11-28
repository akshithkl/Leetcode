class Solution:
    def gridGame(self, grid):
        n = len(grid[0])

        top_sum = sum(grid[0])   # total top row
        bottom_sum = 0

        res = float('inf')

        for i in range(n):
            top_sum -= grid[0][i]     # remaining top right
            res = min(res, max(top_sum, bottom_sum))
            bottom_sum += grid[1][i]  # bottom left collected

        return res

 

grid = [[2,5,4],[1,5,1]]

# grid = [[1,3,1,15],[1,10,3,1]]
# grid = [[2,5,10],[1,5,1]]
sol = Solution()
print(sol.gridGame(grid))

# | Aspect               | Value                |
# | -------------------- | -------------------- |
# | **Problem Type**     | Prefix Sum / Greedy  |
# | **Grid Type**        | 2 × n Matrix         |
# | **Algorithm**        | Greedy + Running Sum |
# | **Technique**        | Prefix/Suffix Sum    |
# | **Time Complexity**  | O(n)                 |
# | **Space Complexity** | O(1)                 |



