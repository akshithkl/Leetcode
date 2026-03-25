class Solution:
    def findRedundantConnection(self, edges):
        from collections import defaultdict

        graph = defaultdict(list)

        def dfs(src, target, visited):
            if src == target:
                return True
            visited.add(src)
            for nei in graph[src]:
                if nei not in visited:
                    if dfs(nei, target, visited):
                        return True
            return False

        for u, v in edges:
            visited = set()
            # if u and v already connected, this edge makes a cycle
            if u in graph and v in graph and dfs(u, v, visited):
                return [u, v]
            # otherwise add edge
            graph[u].append(v)
            graph[v].append(u)

        return []


edges = [[1,2],[1,3],[2,3]]
print(Solution().findRedundantConnection(edges))


# Complexity (Brute Force)
# For each edge, we may DFS through the graph → O(n) per edge.
# With n edges total → O(n²) time.
# Space = O(n) for adjacency list + visited set.