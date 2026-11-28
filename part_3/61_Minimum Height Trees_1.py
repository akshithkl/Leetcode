from collections import deque

class Solution:
    def findMinHeightTrees(self, n, edges):
        if n == 1:
            return [0]

        # Build adjacency list
        graph = {i: [] for i in range(n)}
        degree = [0] * n

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
            degree[u] += 1
            degree[v] += 1

        # Initialize leaves
        queue = deque()
        for i in range(n):
            if degree[i] == 1:
                queue.append(i)

        remaining_nodes = n

        # Remove leaves layer by layer
        while remaining_nodes > 2:
            size = len(queue)
            remaining_nodes -= size

            for _ in range(size):
                leaf = queue.popleft()
                for neighbor in graph[leaf]:
                    degree[neighbor] -= 1
                    if degree[neighbor] == 1:
                        queue.append(neighbor)

        return list(queue)

# n = 4
# edges = [[1,0],[1,2],[1,3]]

n = 6
edges = [[3,0],[3,1],[3,2],[3,4],[5,4]]

# n = 9
# edges = [[4,5],[3,4],[3,0],[3,1],[3,2],[1,6],[6,7],[6,8]]
solution = Solution()
print(solution.findMinHeightTrees(n, edges))

# | **Aspect**            | **Value**                                                                |
# |-----------------------|--------------------------------------------------------------------------|
# | **Problem**           | Minimum Height Trees                                                     |
# | **Algorithm**         | Breadth-First Search (BFS)                                               |                                                
# | **Approach**          | Layered Leaf Removal                                                     |
# | **Technique**         | Graph Representation with Adjacency List                                 | 
# | **Time Complexity**    | O(N) where N is the number of nodes in the tree                         |
# | **Space Complexity**   | O(N) for the adjacency list and degree array                            |
