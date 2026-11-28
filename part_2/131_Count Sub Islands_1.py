class Solution:
    def countSubIslands(self, grid1, grid2) -> int:
        Rows = len(grid1)
        Cols = len(grid1[0])
        visit = set()

        def dfs(r, c):
            if (r < 0 or c < 0 or r == Rows or c == Cols or grid2[r][c] == 0 or (r, c) in visit):
                return True

            visit.add((r, c))
            res = True
            if grid1[r][c] == 0:
                res =  False
                
            
            res = dfs(r - 1, c) and res
            res = dfs(r + 1, c) and res
            res = dfs(r, c - 1) and res
            res = dfs(r, c + 1) and res

            return res
        
        count = 0
        for r in range(Rows):
            for c in range(Cols):
                if grid2[r][c] and (r, c) not in visit and dfs(r, c):
                    count += 1
        
        return count

grid1 = [[1,1,1,0,0],[0,1,1,1,1],[0,0,0,0,0],[1,0,0,0,0],[1,1,0,1,1]]
grid2 = [[1,1,1,0,0],[0,0,1,1,1],[0,1,0,0,0],[1,0,1,1,0],[0,1,0,1,0]]
print(Solution().countSubIslands(grid1, grid2))


# | **Aspect**             | **Details**                                                                                                 |
# | ---------------------- | ----------------------------------------------------------------------------------------------------------- |
# | **Algorithm**          | Depth-First Search (DFS)                                                                                    |
# | **Approach/Technique** | Graph Traversal on a Grid (Flood Fill)                                                                      |
# | **Time Complexity**    | **O(R × C)** – each cell is visited at most once                                                            |
# | **Space Complexity**   | **O(R × C)** – due to `visit` set + recursion stack (worst case all land)                                   |
# | **Key Idea**           | Traverse every island in `grid2`, check if all its land cells exist in `grid1`. If yes, count as sub-island |
