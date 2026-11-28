# Geeks for Geeks

class Solution:
    def matrixMultiplication(self, arr):
        # code here
        n = len(arr)
        dp = [[0] * n for _ in range(n)]
        
        for gap in range(2, n):
            
            for i in range(n - gap):
                j = i + gap
                dp[i][j] = float("inf") 
                
                for k in range(i+1, j):
                    count = (dp[i][k] + dp[k][j] + 
                            (arr[i] * arr[k] * arr[j]))
                    
                    dp[i][j] = min(dp[i][j], count)
        
        return dp[0][n-1]

arr = [2, 1, 3, 4]
print(Solution().matrixMultiplication(arr))