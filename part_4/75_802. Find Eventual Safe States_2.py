class Solution:
    def eventualSafeNodes(self, graph):
        n = len(graph)
        safe = {}

        def dfs(node):
            if node in safe:
                return safe[node]

            safe[node] = False  # Mark as unsafe initially

            for neighbor in graph[node]:
                if not dfs(neighbor):
                    return False

            safe[node] = True  # Mark as safe if all neighbors are safe
            return True


        result = []
        for i in range(n):
            if dfs(i):
                result.append(i)
        return result
    

# | Aspect               | Value                                  |
# | -------------------- | -------------------------------------- |
# | **Problem Type**     | Graph (Eventual Safe Nodes)            |
# | **Graph Type**       | Directed Graph                         |
# | **Algorithm**        | Depth-First Search (DFS)               |
# | **Approach**         | DFS + Cycle Detection (Node Coloring)  |
# | **Technique**        | Recursion + Memoization                |
# | **Time Complexity**  | O(V + E)                               |
# | **Space Complexity** | O(V) (excluding graph storage)         |