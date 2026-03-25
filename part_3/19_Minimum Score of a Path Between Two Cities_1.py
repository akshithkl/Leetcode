from collections import defaultdict
class Solution:
    def minScore(self, n: int, roads):
        # graph = defaultdict(list)
        graph = {i: [] for i in range(1, n + 1)}  # Initialize graph with empty lists
        for a, b, dist in roads:
            graph[a].append((b, dist))
            graph[b].append((a, dist))

        visited = set()
        min_score = [float('inf')]  # use list to make it mutable

        def dfs(city):
            visited.add(city)
            for nei, dist in graph[city]:
                min_score[0] = min(min_score[0], dist)
                if nei not in visited:
                    dfs(nei)

        dfs(1)
        return min_score[0]
n = 4
roads = [[1,2,9],[2,3,6],[2,4,5],[1,4,7]]
sol = Solution()
print(sol.minScore(n, roads))  # Output: 5



# | Part                    | Description                                                               |
# | ----------------------- | ------------------------------------------------------------------------- |
# | **Algorithm**           | Depth-First Search (DFS)                                                  |
# | **Technique**           | Graph traversal + Connected component exploration                         |
# | **Data Structure Used** | Adjacency List (via `defaultdict(list)`), Set for visited nodes           |
# | **Goal**                | Find minimum edge distance in the connected component containing city `1` |
# | **Time Complexity**     | O(V + E)                                                                  |
# | **Space Complexity**    | O(V + E)                                                                  |
