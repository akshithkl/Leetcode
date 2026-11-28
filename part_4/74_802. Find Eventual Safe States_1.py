from collections import deque

class Solution:
    def eventualSafeNodes(self, graph):
        n = len(graph)

        reverse = [[] for _ in range(n)]
        outdegree = [0] * n

        for u in range(n):
            outdegree[u] = len(graph[u])
            for v in graph[u]:
                reverse[v].append(u)

        q = deque()

        for i in range(n):
            if outdegree[i] == 0:
                q.append(i)

        safe = []

        while q:
            node = q.popleft()
            safe.append(node)

            for parent in reverse[node]:
                outdegree[parent] -= 1

                if outdegree[parent] == 0:
                    q.append(parent)

        return sorted(safe)

graph = [[1,2],[2,3],[5],[0],[5],[],[]]

# graph = [[], [0,2,3,4], [3],[4],[]]
solution = Solution()
print(solution.eventualSafeNodes(graph))  # Output: [2, 4, 5, 6]


# | Aspect               | Value                                      |
# | -------------------- | ------------------------------------------ |
# | **Problem Type**     | Graph (Eventual Safe Nodes)                |
# | **Graph Type**       | Directed Graph                             |
# | **Algorithm**        | Topological Sort (Kahn's Algorithm) / DFS  |
# | **Approach**         | Reverse Graph + BFS (using Outdegree)      |
# | **Technique**        | Graph Traversal, Cycle Detection           |
# | **Time Complexity**  | O(V + E)                                   |
# | **Space Complexity** | O(V + E)                                   |