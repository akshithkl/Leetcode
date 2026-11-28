class Solution:
    def minLength(self, s: str) -> int:
        stack = []

        for ch in s:
            if stack:
                if stack[-1] == 'A' and ch == 'B':
                    stack.pop()
                    continue
                if stack[-1] == 'C' and ch == 'D':
                    stack.pop()
                    continue
            stack.append(ch)

        return len(stack)
                
s = "ABFCACDB"
solution = Solution()
print(solution.minLength(s))


# | Aspect               | Value                                      |
# | -------------------- | ------------------------------------------ |
# | Problem Type         | String + Stack                             |
# | Array Type           | Character Array (String)                   |
# | Algorithm            | Stack-based linear scan                    |
# | Approach             | Greedy removal using stack                 |
# | Technique            | Adjacent pair elimination (pattern match)  |
# | Time Complexity      | O(n)                                       |
# | Space Complexity     | O(n)                                       |