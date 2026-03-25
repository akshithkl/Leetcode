class Solution:
    def numSquares(self, n: int) -> int:
        memo = {}
        
        def dp(n):
            if n == 0:
                return 0
            if n in memo:
                return memo[n]

            min_count = float('inf')
            for i in range(1, int(n**0.5) + 1):
                min_count = min(min_count, 1 + dp(n - i*i))
            
            memo[n] = min_count
            return min_count
        
        return dp(n)  # ✅ This line was missing


n = 12
print(Solution().numSquares(n))
# Explanation: 12 = 4 + 4 + 4.

# | **Aspect**              | **Details**                                          |
# | ----------------------- | ---------------------------------------------------- |
# | **Approach**            | Recursive + Memoization                              |
# | **Time Complexity**     | $O(n \cdot \sqrt{n})$                                |
# | **Space Complexity**    | $O(n)$ (due to recursion + memo table)               |
# | **Data Structure Used** | Dictionary `memo` for storing results of subproblems |
