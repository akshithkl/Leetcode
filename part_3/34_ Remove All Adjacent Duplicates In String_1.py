class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []
        for char in s:
            if stack and stack[-1] == char:
                stack.pop()     # remove adjacent duplicate
            else:
                stack.append(char)
        return ''.join(stack)
    
s = "abbaca"
solution = Solution()
print(solution.removeDuplicates(s))  # Output: "ca"

# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Stack                                            |
# | **Technique**           | Stack-based Character Processing                 |
# | **Data Structure Used** | List (as Stack)                                  |
# | **Time Complexity**     |  O(n)                                            |
# | **Space Complexity**    |  O(n)                                            |

# Stack to remove adjacent duplicates
