class Solution:
    def sumBase(self, n: int, k: int) -> int:
        total = 0
        while n > 0:
            total += n % k   
            n //= k        
        return total

n = 34
k = 6
sol = Solution()
print(sol.sumBase(n, k))  # Output: 9

# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Mathematical Simulation                          |
# | **Technique**           | Repeated Division and Modulus                     |
# | **Data Structure Used** | Variables for Accumulation                        |
# | **Time Complexity**     |  O(log n) base k                                 |
# | **Space Complexity**    |  O(1)                                            |
