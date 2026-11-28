class Solution:
    def removeDuplicateLetters(self, s: str) -> str:

        unique = set(s)
        ans = None

        def backtrack(i, path):

            nonlocal ans

            # Reached end
            if i == len(s):

                # Valid subsequence
                if set(path) == unique and len(path) == len(unique):

                    temp = "".join(path)

                    if ans is None or temp < ans:
                        ans = temp

                return

            # Take character if not already used
            if s[i] not in path:
                path.append(s[i])
                backtrack(i + 1, path)
                path.pop()

            # Skip character
            backtrack(i + 1, path)

        backtrack(0, [])

        return ans

s = "cbacdcbc"
sol = Solution()
print(sol.removeDuplicateLetters(s))  # Output: "abc"

# | Aspect               | Value                              |
# | -------------------- | ---------------------------------- |
# | Problem Type         | Backtracking / Greedy              |
# | Array Type           | String / Character Array           |
# | Algorithm            | Brute Force Recursion              |
# | Approach             | Generate All Subsequences          |
# | Technique            | Backtracking                       |
# | Time Complexity      | O(2^n * n)                         |
# | Space Complexity     | O(n)                               |