class Solution:
    def tribonacci(self, n: int) -> int:
        # Base cases
        if n == 0:
            return 0
        if n == 1 or n == 2:
            return 1
        
        # Direct recursive calls (no memoization)
        return (self.tribonacci(n - 1) +
                self.tribonacci(n - 2) +
                self.tribonacci(n - 3))

# Test
print(Solution().tribonacci(6))  # Output: 24



# | Algorithm technique | Recursion (no optimization) |
# | Time Complexity | O(3ⁿ) (exponential) |
# | Space Complexity | O(n) recursion stack |