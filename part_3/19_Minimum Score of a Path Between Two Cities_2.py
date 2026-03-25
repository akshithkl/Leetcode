class Solution:
    def minScore(self, n: int, roads):
        graph = {}   # normal dictionary

        # Build adjacency list manually
        for a, b, dist in roads:
            if a not in graph:
                graph[a] = []
            if b not in graph:
                graph[b] = []
            graph[a].append((b, dist))
            graph[b].append((a, dist))

        visited = set()

        def dfs(city):
            visited.add(city)
            current_min = float('inf')  # local min for this call
            for nei, dist in graph[city]:
                current_min = min(current_min, dist)
                if nei not in visited:
                    current_min = min(current_min, dfs(nei))
            return current_min

        return dfs(1)

n = 4
roads = [[1,2,9],[2,3,6],[2,4,5],[1,4,7]]
sol = Solution()
print(sol.minScore(n, roads))

# | Part                    | Description                                                               |
# | ----------------------- | ------------------------------------------------------------------------- |
# | **Algorithm**           | Depth-First Search (DFS)                                                  |
# | **Technique**           | Graph traversal + Connected component exploration                         |
# | **Data Structure Used** | Adjacency List (via normal dict), Set for visited nodes                   |
# | **Goal**                | Find minimum edge distance in the connected component containing city `1` |
# | **Time Complexity**     | O(V + E)                                                                  |
# | **Space Complexity**    | O(V + E)                                                                  |
