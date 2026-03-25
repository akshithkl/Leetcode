class Solution:
    def tribonacci(self, n: int) -> int:
        # Base cases
        if n == 0:
            return 0
        if n == 1 or n == 2:
            return 1
        
        # DP array to store values
        dp = [0] * (n + 1)
        dp[0], dp[1], dp[2] = 0, 1, 1
        
        # Fill the table iteratively
        for i in range(3, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2] + dp[i - 3]
        
        return dp[n]

# Test
print(Solution().tribonacci(6))  # Output: 24


# | Algorithm technique | Bottom-up DP (Tabulation) |
# | Time Complexity | O(n) |
# | Space Complexity | O(n) (can be reduced to O(1)) |