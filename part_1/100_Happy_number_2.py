class Solution:
    def isHappy(self, n):

        seen = set()   # store numbers we already saw

        while n != 1 and n not in seen:
            seen.add(n)

            total = 0
            while n > 0:
                digit = n % 10
                total += digit * digit
                n //= 10

            n = total

        return n == 1


# Test
sol = Solution()
# print(sol.isHappy(19))   # True
print(sol.isHappy(2))    # False


# | Aspect               | Value                  |
# | -------------------- | ---------------------- |
# | **Problem Type**     | Math + Cycle Detection |
# | **Algorithm**        | Simulation             |
# | **Approach**         | HashSet tracking       |
# | **Technique**        | Detect repetition      |
# | **Time Complexity**  | O(log n)               |
# | **Space Complexity** | O(log n)               |
