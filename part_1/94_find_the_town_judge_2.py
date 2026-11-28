class Solution(object):
    def findJudge(self, n, trust):
        
        degree = [0] * (n + 1)

        for a, b in trust:
            degree[a] -= 1  # a trusts someone
            degree[b] += 1  # b is trusted by someone

        for i in range(1, n + 1):
            if degree[i] == n - 1:
                return i

        return -1


n = 3
trust = [[1, 3], [2, 3]]
sol = Solution()
print(sol.findJudge(n,trust))