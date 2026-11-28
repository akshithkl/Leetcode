
class Solution:
    def isNegativeWeightCycle(self, V, edges):

        # Initialize every vertex with distance 0
        dist = [0] * V

        # Bellman-Ford: V iterations
        for i in range(V):

            for u, vi, w in edges:

                if dist[u] + w < dist[vi]:
                    dist[vi] = dist[u] + w

                    # Update in Vth iteration means negative cycle
                    if i == V - 1:
                        return True

        return False



# Example
n = 4
# edges = [[0, 3, 6], [1, 0, 4], [1, 2, 6], [3, 1, 2]] # postive edge
edges = [[1, 0, 4], [3, 1, -2], [1, 2, -6], [2, 3, 5]] # negative edge

obj = Solution()
print(obj.isNegativeWeightCycle(n, edges))


# Aspect	Value
# Algorithm	Bellman-Ford
# Graph Type	Directed, weighted
# Negative weights	Supported
# Negative cycle detection	Yes
# Time Complexity	\(O(V \times E)\)
# Auxiliary Space	\(O(V)\)
# Input Space	\(O(E)\)