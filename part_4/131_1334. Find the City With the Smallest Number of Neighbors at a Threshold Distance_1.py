
class Solution:
    def findTheCity(self, n: int, edges: list[list[int]], distanceThreshold: int) -> int:

        # Step 1: Initialize distance matrix
        dist = [[float("inf")] * n for _ in range(n)]

        # Distance from a city to itself is 0
        for i in range(n):
            dist[i][i] = 0

        # Step 2: Build graph
        for u, v, w in edges:
            dist[u][v] = w
            dist[v][u] = w

        # Step 3: Floyd-Warshall algorithm
        for k in range(n):
            for i in range(n):
                for j in range(n):

                    if dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]

        # Step 4: Count reachable cities
        answer = -1
        min_count = float("inf")

        for i in range(n):

            count = 0

            for j in range(n):
                if i != j and dist[i][j] <= distanceThreshold:
                    count += 1

            # Choose greatest city number in case of tie
            if count <= min_count:
                min_count = count
                answer = i

        return answer


# Test in VS Code
sol = Solution()

n = 4
edges = [
    [0, 1, 3],
    [1, 2, 1],
    [1, 3, 4],
    [2, 3, 1]
]

distanceThreshold = 4

print(sol.findTheCity(n, edges, distanceThreshold))

# Floyd–Warshall Best algo for this:

# Aspect	Value
# Problem Type	Graph
# Array Type	Weighted, Undirected Graph
# Algorithm	Floyd–Warshall
# Approach	All-Pairs Shortest Path
# Technique	Dynamic Programming, Distance Matrix
# Time Complexity	\(O(V^3)\)
# Space Complexity	\(O(V^2)\)
