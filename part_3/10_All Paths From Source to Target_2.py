from collections import deque

class Solution:
    def allPathsSourceTarget(self, graph):
        n = len(graph)

        queue = deque([[0]])
        result = []

        while queue:
            path = queue.popleft()

            node = path[-1]

            # Reached destination
            if node == n - 1:
                result.append(path)
                continue

            # Explore neighbors
            for nei in graph[node]:
                new_path = path + [nei]
                queue.append(new_path)

        return result

graph = [[1,2],[3],[3],[ ]]
# graph = [[4,3,1],[3,2,4],[3],[4],[]]

solution = Solution()
print(solution.allPathsSourceTarget(graph))