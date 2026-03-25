from collections import deque

class Solution:
    def minScore(self, n: int, roads) -> int:
        graph = {}

        # Build graph
        for a, b, dist in roads:
            if a not in graph:
                graph[a] = []
            if b not in graph:
                graph[b] = []

            graph[a].append((b, dist))
            graph[b].append((a, dist))

        visited = set()
        queue = deque([1])
        visited.add(1)

        min_score = float('inf')

        while queue:
            city = queue.popleft()

            for nei, dist in graph[city]:
                min_score = min(min_score, dist)

                if nei not in visited:
                    visited.add(nei)
                    queue.append(nei)

        return min_score


# Example
n = 4
roads = [[1,2,9],[2,3,6],[2,4,5],[1,4,7]]

obj = Solution()
print(obj.minScore(n, roads))

# | Part                    | Description                                                               |
# | ----------------------- | ------------------------------------------------------------------------- |
# | **Algorithm**           | Breadth-First Search (BFS)                                                  |
# | **Technique**           | Graph traversal + Connected component exploration                         |
# | **Data Structure Used** | Adjacency List (via `defaultdict(list)`), Set for visited nodes, Queue for BFS           |
# | **Goal**                | Find minimum edge distance in the connected component containing city `1`
# | **Time Complexity**     | O(V + E)                                                                  |
# | **Space Complexity**    | O(V + E)                                                                  |