class Solution:
    def integerBreak(self, n: int) -> int:
        if n <= 3:
            return n - 1  # because must split into at least 2 numbers
        
        product = 1
        while n > 4:
            product *= 3
            n -= 3
        product *= n
        return product

n = 10
print(Solution().integerBreak(n))    

# Approach/Technique: Greedy Mathematical Approach
# Time Complexity: O(n) → effectively O(1)
# Space Complexity: O(1)