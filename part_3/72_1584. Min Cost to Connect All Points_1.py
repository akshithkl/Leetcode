class Solution:
    def minCostConnectPoints(self, points):
        n = len(points)
        visited = [False] * n
        minDist = [float('inf')] * n
        
        minDist[0] = 0
        result = 0
        
        for _ in range(n):
            # pick unvisited node with minimum cost
            u = -1
            for i in range(n):
                if not visited[i] and (u == -1 or minDist[i] < minDist[u]):
                    u = i
            
            visited[u] = True
            result += minDist[u]
            
            # update distances
            x1, y1 = points[u]
            for v in range(n):
                if not visited[v]:
                    x2, y2 = points[v]
                    cost = abs(x1 - x2) + abs(y1 - y2)
                    minDist[v] = min(minDist[v], cost)
        
        return result

points = [[0,0],[2,2],[3,10],[5,2],[7,0]]
sol = Solution()
print(sol.minCostConnectPoints(points))


# | Aspect           | Answer               |
# | ---------------- | -------------------- |
# | Problem Type     | Graph                |
# | Algorithm        | **Prim’s Algorithm** |
# | Technique        | **Greedy**           |
# | Data Structure   | Arrays               |
# | Time Complexity  | **O(n²)**            |
# | Space Complexity | **O(n)**             |
# | Graph Type       | Complete Graph       |
# | Edge Weight      | Manhattan Distance   |
