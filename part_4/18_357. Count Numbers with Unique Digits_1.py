class Solution:
    def countNumbersWithUniqueDigits(self, n: int) -> int:
        if n == 0:
            return 1
        
        total = 10  # for n = 1
        unique = 9  # first digit (1–9)
        available = 9  # remaining digits
        
        for i in range(2, n + 1):
            unique *= available
            total += unique
            available -= 1
        
        return total
    
n = 2
solution = Solution()
print(solution.countNumbersWithUniqueDigits(n))  # Output: 91


# | Aspect               | Value                          |
# | -------------------- | ------------------------------ |
# | Problem Type         | Math / Combinatorics           |
# | Algorithm            | Permutation Counting           |
# | Approach             | Digit-wise counting            |
# | Technique            | Multiplicative counting        |
# | Time Complexity      | O(n)                           |
# | Space Complexity     | O(1)                           |