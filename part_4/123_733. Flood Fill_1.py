from collections import deque
class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        m = len(image)
        n = len(image[0])
        direction = [(0, 1), (1,0), (-1,0), (0,-1)]
        q = deque([(sr, sc)])
        same = image[sr][sc]

        if image[sr][sc] == color:
            return image

        image[sr][sc] = color
        while q:
            sr, sc = q.popleft()
            

            for r, c in direction:
                nr = sr + r
                nc = sc + c

                if 0 <= nr < m and 0 <= nc < n: 
                    if same == image[nr][nc]:  
                        q.append((nr, nc))
                        image[nr][nc] = color
        
        return image


image = [[1,1,1],[1,1,0],[1,0,1]]
sr = 1
sc = 1
color = 2

print(Solution().floodFill(image, sr,  sc, color))


# | Aspect               | Value                                      |
# | -------------------- | ------------------------------------------ |
# | **Problem Type**     | Grid Traversal / Connected Components      |
# | **Array Type**       | 2D Matrix                                  |
# | **Algorithm**        | Breadth-First Search (BFS)                 |
# | **Approach**         | Traverse all connected pixels of same color|
# | **Technique**        | Queue + 4-Directional Traversal            |
# | **Time Complexity**  | O(m × n)                                   |
# | **Space Complexity** | O(m × n)                                   |