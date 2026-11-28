# IN Geeks for geeks
class Solution:
    def floydWarshall(self, dist):
        n = len(dist)
        INF = 100000000

        for k in range(n):
            for i in range(n):
                for j in range(n):

                    if dist[i][k] != INF and dist[k][j] != INF:
                        dist[i][j] = min(
                            dist[i][j],
                            dist[i][k] + dist[k][j]
                        )

        return dist


dist = [
    [0, 4, 108, 5, 108],
    [108, 0, 1, 108, 6],
    [2, 108, 0, 3, 108],
    [108, 108, 1, 0, 2],
    [1, 108, 108, 4, 0]
]

sol = Solution()
result = sol.floydWarshall(dist)

for row in result:
    print(row)



# Aspect	Complexity
# Algorithm	Floyd–Warshall
# Graph Type	Weighted Directed Graph
# Representation	Adjacency Matrix
# Approach	Dynamic Programming
# Technique	Intermediate Vertex
# Time Complexity	O(V³)
# Space Complexity	O(V²)
# Auxiliary Space	O(1)