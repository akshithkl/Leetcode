class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        stack = []
        count = 0

        for p in s:
            if p == "(":
                stack.append(p)
            else:
                if stack:
                    stack.pop()
                else:
                    count += 1
        return len(stack) + count

s = "()))(("
solution = Solution()
print(solution.minAddToMakeValid(s))

# | Aspect               | Value                                           |
# | -------------------- | ----------------------------------------------- |
# | **Problem Type**     | Parentheses Balancing                           |
# | **Array Type**       | String                                          |
# | **Algorithm**        | Greedy                                          |
# | **Approach**         | Count unmatched opening and closing parentheses |
# | **Technique**        | Counter / Simulation                            |
# | **Time Complexity**  | `O(n)`                                          |
# | **Space Complexity** | `O(n)`                                          |
