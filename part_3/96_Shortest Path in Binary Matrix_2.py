class Solution:
    def shortestPathBinaryMatrix(self, grid) -> int:
        n = len(grid)
        
        if grid[0][0] == 1 or grid[n-1][n-1] == 1:
            return -1
        
        directions = [
            (0, 1), (1, 0), (1, 1),
            (-1, -1), (-1, 0), (0, -1),
            (-1, 1), (1, -1)
        ]
        
        self.ans = float("inf")
        visit = set()
        
        def dfs(r, c, length):
            # Out of bounds or invalid
            if (r < 0 or c < 0 or r >= n or c >= n or
                grid[r][c] == 1 or (r, c) in visit):
                return
            
            # Reached destination
            if r == n - 1 and c == n - 1:
                self.ans = min(self.ans, length)
                return
            
            visit.add((r, c))
            
            for dr, dc in directions:
                 dfs(r + dr, c + dc, length + 1)
            
            visit.remove((r, c))   # backtracking
        
        dfs(0, 0, 1)
        
        return self.ans if self.ans != float("inf") else -1


# grid = [[0,0,0],[1,1,0],[1,1,0]]
grid = [[0,0,0],[0,0,0],[0,0,0]]
sol = Solution()
print(sol.shortestPathBinaryMatrix(grid))


# | **Aspect**           | **Value**                                            |
# | -------------------- | ---------------------------------------------------- |
# | **Algorithm**        | DFS with Backtracking                                |
# | **Approach**         | Explore all possible paths and track minimum length  |
# | **Technique**        | Recursion + Backtracking                             |
# | **Time Complexity**  | `O(8^(n²))` worst case (explores all possible paths) |
# | **Space Complexity** | `O(n²)` (recursion stack + visited set)              |
