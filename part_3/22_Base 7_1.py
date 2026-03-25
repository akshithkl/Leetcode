class Solution:
    def convertToBase7(self, num: int) -> str:
       # Handle zero
        if num == 0:
            return "0"

        # Track sign
        negative = num < 0
        num = abs(num)

        result = ""

        # Convert to base 7
        while num > 0:
            remainder = num % 7
            result = str(remainder) + result  # prepend
            num //= 7

        # Add sign if needed
        if negative:
            result = "-" + result

        return result 

n = 100
sol = Solution()
print(sol.convertToBase7(n))  # Output: "202"

# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Manual base conversion (divide & take remainder) |
# | **Technique**           | Math-based conversion loop                       |
# | **Data Structure Used** | String concatenation                             |

# | Metric    | Complexity   | Explanation                             |
# | --------- | ------------ | --------------------------------------- |
# | **Time**  | O(log₇(num)) | We divide `num` by 7 until it becomes 0 |
# | **Space** | O(log₇(num)) | To store digits of the base-7 number    |
