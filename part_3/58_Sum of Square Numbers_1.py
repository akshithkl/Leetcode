class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        a, b = 0, int(c**0.5)

        while a <= b:
            s = a*a + b*b
            if s == c:
                return True
            elif s < c:
                a += 1
            else:
                b -= 1

        return False

c = 5
print(Solution().judgeSquareSum(c))

# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Two Pointers                                                             |
# | **Approach**          | Sum of Squares Checking                                                 |
# | **Technique**         | Iterative Two-Pointer Search                                             |
# Time: O(√C)
# where C is the input number.
# Space: O(1)
