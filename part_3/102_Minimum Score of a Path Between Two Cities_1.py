
class Solution:
    def minScore(self, n: int, roads) -> int:
        graph = {}
        for a, b, dist in roads:
            if a not in graph:
                graph[a] = []
            if b not in graph:
                graph[b] = []
                
            graph[a].append((b, dist))
            graph[b].append((a, dist))

        visited = set()
        min_score = float('inf')

        def dfs(city):
            nonlocal min_score

            visited.add(city)
            for nei, dist in graph[city]:
                min_score = min(min_score, dist)
                if nei not in visited:
                    dfs(nei)

        dfs(1)
        return min_score


n = 4
roads = [[1,2,9],[2,3,6],[2,4,5],[1,4,7]]
obj = Solution()
print(obj.minScore(n, roads))  # Output: 5 (the path is

# | Part                    | Description                                                               |
# | ----------------------- | ------------------------------------------------------------------------- |
# | **Algorithm**           | Depth-First Search (DFS)                                                  |
# | **Technique**           | Graph traversal + Connected component exploration                         |
# | **Data Structure Used** | Adjacency List (via `defaultdict(list)`), Set for visited nodes           |
# | **Goal**                | Find minimum edge distance in the connected component containing city `1` |
# | **Time Complexity**     | O(V + E)                                                                  |
# | **Space Complexity**    | O(V + E)                                                                  |
