class Solution:
    def plusOne(self, digits):
        for i in range(len(digits) - 1, -1, -1):

            # If digit is less than 9
            if digits[i] < 9:
                digits[i] += 1
                return digits

            # If digit is 9
            digits[i] = 0

            # If all digits were 9
        return [1] + digits

a = Solution()
b = a.plusOne([1, 2, 3])  # Pass the list correctly
print(b)  # Output: [1, 2, 4]

b = a.plusOne([4,3,2,1])  
print(b)

b = a.plusOne([1, 2, 9])  
print(b) 

b = a.plusOne([9])  
print(b)

b = a.plusOne([9, 9, 9])
print(b)  # Output: [1, 0, 0, 0]



# | Aspect               | Value                               |
# | -------------------- | ----------------------------------- |
# | **Problem Type**     | Array Manipulation                   |
# | **Array Type**       | 1D Array (Digits)                    |
# | **Algorithm**        | Iteration + Carry Handling            |
# | **Approach**         | Reverse Iteration + In-place Update   |
# | **Technique**        | Greedy + Carry Propagation            |
# | **Time Complexity**  | **O(n)**                             |
# | **Space Complexity** | **O(1)** (excluding output)           |

#  this is leetcode 66. Plus One