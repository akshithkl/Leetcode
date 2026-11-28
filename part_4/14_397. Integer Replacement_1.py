class Solution:
    def integerReplacement(self, n: int) -> int:
        memo = {}

        def dp(x):
            if x == 1:
                return 0
            
            if x in memo:
                return memo[x]

            if x % 2 == 0:
                ans = 1 + dp(x // 2)
            else:
                ans = 1 + min(dp(x + 1), dp(x - 1))

            memo[x] = ans
            return ans

        return dp(n)
    
n = 1234
sol = Solution()
print(sol.integerReplacement(n))


# | Aspect               | Value                                      |
# | -------------------- | ------------------------------------------ |
# | Problem Type         | Dynamic Programming + Greedy               |
# | Array Type           | Not applicable (Integer / Bit-based)       |
# | Algorithm            | Recursion + Memoization (Top-Down DP)      |
# | Approach             | Try both operations for odd, divide if even|
# | Technique            | Overlapping Subproblems + Optimal Substructure |
# | Time Complexity      | O(log n)                                  |
# | Space Complexity     | O(log n)                                  |

