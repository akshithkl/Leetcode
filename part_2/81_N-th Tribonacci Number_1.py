class Solution:
    def tribonacci(self, n: int) -> int:
        memo = [-1] * (n + 1)

        def TribonacciNumber(k):
            # Base cases
            if k == 0:
                return 0
            if k == 1 or k == 2 :
                return 1
            
            # If already computed
            if memo[k] != -1:
                return memo[k]
            
            # Recurrence relation
            memo[k] = (TribonacciNumber(k - 1) +
                       TribonacciNumber(k - 2) +
                       TribonacciNumber(k - 3))
            return memo[k]
        
        return TribonacciNumber(n)

# Test
print(Solution().tribonacci(4))  # Output: 4


# | Aspect              | Value                             |
# | ------------------- | --------------------------------- |
# | Algorithm technique | Top-down DP (Memoization)         |
# | Time Complexity     | **O(n)**                          |
# | Space Complexity    | **O(n)** (memo + recursion stack) |


        
