class Solution:
    def removeInvalidParentheses(self, s: str):
        # Step 1: Count invalid '(' and ')'
        left_remove = 0
        right_remove = 0

        for ch in s:
            if ch == "(":
                left_remove += 1
            elif ch == ")":
                if left_remove == 0:
                    right_remove += 1
                else:
                    left_remove -= 1

        result = set()

        # Step 2: Backtracking
        def dfs(index, path, left_count, right_count, left_remove, right_remove):
            # Reached the end
            if index == len(s):
                if left_remove == 0 and right_remove == 0:
                    result.add(path)
                return

            ch = s[index]

            # Option 1: Remove current parenthesis
            if ch == "(" and left_remove > 0:
                dfs(index + 1, path,
                    left_count, right_count,
                    left_remove - 1, right_remove)

            if ch == ")" and right_remove > 0:
                dfs(index + 1, path,
                    left_count, right_count,
                    left_remove, right_remove - 1)

            # Option 2: Keep current character
            if ch != "(" and ch != ")":
                dfs(index + 1,
                    path + ch,
                    left_count,
                    right_count,
                    left_remove,
                    right_remove)

            elif ch == "(":
                dfs(index + 1,
                    path + ch,
                    left_count + 1,
                    right_count,
                    left_remove,
                    right_remove)

            elif right_count < left_count:
                dfs(index + 1,
                    path + ch,
                    left_count,
                    right_count + 1,
                    left_remove,
                    right_remove)

        dfs(0, "", 0, 0, left_remove, right_remove)

        return list(result)
    
s = "()())()"

sol = Solution()
print(sol.removeInvalidParentheses(s))