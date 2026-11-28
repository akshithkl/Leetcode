class Solution:
    def calculateMinimumHP(self, dungeon: list[list[int]]) -> int:
        m = len(dungeon)
        n = len(dungeon[0])


        dp = [[0]*n for _ in range(m)]

        if dungeon[m-1][n-1] < 0:
            dp[m-1][n-1] = dungeon[m-1][n-1]
        else:
            dp[m-1][n-1] = 0
        

        for i in range(m-2, -1, -1):
            dp[i][n-1] = min(0, dp[i+1][n-1] + dungeon[i][n-1])
        
        for j in range(n-2, -1, -1):
            dp[m-1][j] = min(0, dp[m-1][j+1] + dungeon[m-1][j])

        
        for i in range(m-2, -1, -1):
            for j in range(n-2, -1, -1):

                total =  max(dp[i+1][j], dp[i][j+1]) + dungeon[i][j]
                if total < 0:
                    dp[i][j] = total
                else:
                    dp[i][j] = 0
        
        if dp[0][0] > 0:
            return 1
        else:
            return abs(dp[0][0]) + 1


dungeon = [[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]
# dungeon = [[0,0]]
print(Solution().calculateMinimumHP(dungeon))