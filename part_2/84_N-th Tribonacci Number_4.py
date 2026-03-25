class Solution:
    def tribonacci(self, n: int) -> int:
        # Base cases
        if n == 0:
            return 0
        if n == 1 or n == 2:
            return 1
        
        a, b, c = 0, 1, 1  # T0, T1, T2
        
        for _ in range(3, n + 1):
            a, b, c = b, c, a + b + c  # Slide the window forward
        
        return c

# Test
print(Solution().tribonacci(6))  # Output: 24


# | Algorithm technique | Bottom-up DP with sliding window |
# | Time Complexity | O(n) |
# | Space Complexity | O(1) |