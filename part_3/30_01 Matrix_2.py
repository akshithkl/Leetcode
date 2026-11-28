from collections import deque
class Solution:
    def updateMatrix(self, mat):
        m = len(mat)
        n  = len(mat[0])
        q = deque()
        visit = set()
        directions = [(0,1),(1,0),(0,-1),(-1,0)]
        res = [[0] * n for i in range(m)]

        for r in range(m):
            for c in range(n):
                if mat[r][c] == 0:
                    q.append((r,c,0))
                    visit.add((r, c))
        
        while q:
            r, c, v = q.popleft()

            res [r][c] = v

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < m and 0 <= nc < n:
                    if mat[nr][nc] != 0 and (nr, nc) not in visit:
                        visit.add((nr, nc))
                        q.append((nr, nc, v +1))
        
        return res



mat = [[1, 0, 1, 1, 1, 1, 1],
       [1, 1, 1, 1, 1, 1, 0],
       [1, 1, 1, 0, 1, 1, 1],
       [1, 1, 1, 1, 1, 1, 1]]

sol = Solution()
print(sol.updateMatrix(mat))