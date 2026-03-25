class Solution:
    def allPathsSourceTarget(self, graph):
        res = []
        path = []

        def dfs(node):
            path.append(node)
            # If reached the target node
            if node == len(graph) - 1:
                res.append(list(path))
            else:
                for nei in graph[node]:
                    dfs(nei)
            # Backtrack
            path.pop()           

        dfs(0)
        return res

# Example usage
graph = [[1,2],[3],[3],[ ]]
# graph = [[4,3,1],[3,2,4],[3],[4],[]]

solution = Solution()
print(solution.allPathsSourceTarget(graph))

# | Aspect               | Description                                                              |
# | -------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**        | Depth-First Search (DFS)                                                 |
# | **Technique**        | Backtracking                                                             |
# | **Graph Type**       | Directed Acyclic Graph (DAG)                                             |
# | **Time Complexity**  | O(2ᴺ × N)                                                                |
# | **Space Complexity** | O(N) auxiliary (O(N × P) total including output)                         |
# | **Use Case**         | Enumerate all paths in a DAG (e.g., route generation, dependency chains) |
