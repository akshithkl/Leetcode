class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        open_p = 0
        close_p = 0

        for p in s:
            if p == "(":
                open_p += 1
            else:
                if open_p > 0:
                    open_p -= 1
                else:
                    close_p += 1

        return open_p + close_p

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
# | **Space Complexity** | `O(1)`                                          |
