class Solution:
    def divisorGame(self, n: int) -> bool:
        dp = [False] * (n + 1)  # dp[i] = can win from i
        
        # Base case: dp[1] = False (can't move)
        dp[1] = False
        
        # Fill dp table from 2 up to n
        for num in range(2, n + 1):
            for x in range(1, num):
                if num % x == 0 and dp[num - x] == False:
                    dp[num] = True
                    break  # found a winning move, no need to check more
        
        return dp[n]

# Test
n = 8
print(Solution().divisorGame(n))



# | Aspect              | Value                     |
# | ------------------- | ------------------------- |
# | Algorithm technique | Bottom-up DP (Tabulation) |
# | Time Complexity     | **O(n²)** in worst case   |
# | Space Complexity    | **O(n)**                  |
