
from collections import deque

class Solution:
    def minScore(self, n: int, roads):
        graph = {i: [] for i in range(1, n + 1)}

        # Build undirected graph
        for a, b, dist in roads:
            graph[a].append((b, dist))
            graph[b].append((a, dist))

        visited = set()
        queue = deque([1])

        min_score = float('inf')
        visited.add(1)

        while queue:
            city = queue.popleft()

            for nei, dist in graph[city]:

                # Update minimum distance
                min_score = min(min_score, dist)

                if nei not in visited:
                    visited.add(nei)
                    queue.append(nei)

        return min_score


n = 4
roads = [[1, 2, 9], [2, 3, 6], [2, 4, 5], [1, 4, 7]]

sol = Solution()
print(sol.minScore(n, roads))  # 5
