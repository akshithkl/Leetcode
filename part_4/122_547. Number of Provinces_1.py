class Solution:
    def findCircleNum(self, isConnected):
        n = len(isConnected)
        visited = [False] * n
        provinces = 0

        def dfs(city):
            visited[city] = True

            for next_city in range(n):
                if isConnected[city][next_city] == 1 and not visited[next_city]:
                    dfs(next_city)
                    

        for city in range(n):
            if not visited[city]:
                provinces += 1
                dfs(city)

        return provinces

isConnected = [[1,1,0],[1,1,0],[0,0,1]]
print(Solution().findCircleNum(isConnected))


# | Aspect               | Value                                      |
# |----------------------|--------------------------------------------|
# | Problem Type         | Graph / Connected Components               |
# | Array Type           | 2D Array (Adjacency Matrix)                |
# | Algorithm             | DFS (Depth-First Search)                   |
# | Approach              | Graph Traversal                            |
# | Technique             | Visited Array + DFS                        |
# | Time Complexity       | O(n²)                                      |
# | Space Complexity      | O(n)                                       |