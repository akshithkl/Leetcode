class Solution:
    def maximum69Number(self, num: int) -> int:
        digits = list(map(int, str(num)))
        max_value = num

        for i in range(len(digits)):
            modified = digits.copy()
            modified[i] = 9
            current = int("".join(map(str, modified)))
            max_value = max(max_value, current)

        return max_value

num = 9669
a = Solution()
print(a.maximum69Number(num))

# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Brute Force with Digit Manipulation                                      |
# | **Approach**          | Iterative Digit Replacement                                             |
# | **Technique**         | Copy and Modify Digits                                                  |
# | **Time Complexity**   | `O(n^2)` (where n is the number of digits in the input number)            |
# | **Space Complexity**  | `O(n)` (for storing digit lists)                                         |
