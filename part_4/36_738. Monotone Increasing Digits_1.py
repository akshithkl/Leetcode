class Solution:
    def monotoneIncreasingDigits(self, n: int) -> int:
        digits = list(str(n))
        mark = len(digits)

        # Traverse from right to left
        for i in range(len(digits) - 1, 0, -1):

            # If order breaks
            if digits[i] < digits[i - 1]:

                # Decrease previous digit
                digits[i - 1] = str(int(digits[i - 1]) - 1)

                # Remember position
                mark = i

        # Fill remaining with 9
        for i in range(mark, len(digits)):
            digits[i] = '9'

        return int("".join(digits))

n = 99
# n = 332 
# n = 10
s = Solution()
print(s.monotoneIncreasingDigits(n))  # Output: 9

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Greedy                       |
# | **Array Type**       | Digits / Integer Array       |
# | **Algorithm**        | Greedy Traversal             |
# | **Approach**         | Right-to-Left Scan           |
# | **Technique**        | Digit Manipulation           |
# | **Time Complexity**  | O(d)                         |
# | **Space Complexity** | O(d)                         |