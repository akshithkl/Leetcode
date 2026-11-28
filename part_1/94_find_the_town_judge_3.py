class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:

        graph = {i: [] for i in range(1, n + 1)}
        indegree = [0] * (n + 1)

        for u, v in trust:
            graph[u].append(v)
            indegree[v] += 1

        for i in range(1, n + 1):
            if len(graph[i]) == 0 and indegree[i] == n - 1:
                return i

        return -1


n = 3
trust = [[1, 3], [2, 3]]
sol = Solution()
print(sol.findJudge(n,trust))