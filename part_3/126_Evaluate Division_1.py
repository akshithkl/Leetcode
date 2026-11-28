class Solution:
    def calcEquation(self, equations, values, queries):

        graph = {}

        # Step 1: Build graph
        for (c1, c2), val in zip(equations, values):

            if c1 not in graph:
                graph[c1] = []
            if c2 not in graph:
                graph[c2] = []

            graph[c1].append((c2, val))
            graph[c2].append((c1, 1 / val))

        # Step 2: DFS
        def dfs(src, dst, visited, product):

            if src == dst:
                return product

            visited.add(src)


            for nei, weight in graph[src]:
                if nei not in visited:
                    result = dfs(nei, dst, visited, product * weight)
                    if result != -1:
                        return result

            return -1

        # Step 3: Answer queries
        ans = []

        for a, b in queries:

            if a not in graph or b not in graph:
                ans.append(-1.0)
            else:
                ans.append(dfs(a, b, set(), 1))

        return ans
    

equations = [["a","b"],["b","c"]]
values = [2.0,3.0]
queries = [["a","c"],["b","a"],["a","e"],["a","a"],["x","x"]]

obj = Solution()
print(obj.calcEquation(equations, values, queries))

 
# Depth-First Search
# Graph Coloring
# Recursion

# | Aspect               | Value                                   |
# | -------------------- | --------------------------------------- |
# | **Problem Type**     | Graph Traversal                         |
# | **Graph Type**       | Directed Weighted Graph                  |
# | **Algorithm**        | Depth First Search (DFS)                |
# | **Approach**         | Backtracking DFS                        |
# | **Time Complexity**  | O(V + E) for building graph + O(Q * (V + E)) for queries |
# | **Space Complexity** | O(V + E) for graph + O(V) for visited set + O(Q) for answer list |
    