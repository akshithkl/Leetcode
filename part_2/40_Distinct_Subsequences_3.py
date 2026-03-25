class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        def dfs(i, j):
            # If all characters of t are matched
            if j == len(t):
                return 1
            # If s is exhausted but t is not matched
            if i == len(s):
                return 0

            if s[i] == t[j]:
                # Two choices: take s[i] or skip it
                return dfs(i + 1, j + 1) + dfs(i + 1, j)
            else:
                # Skip s[i]
                return dfs(i + 1, j)

        return dfs(0, 0)



s = "babgbag"
t = "bag"
sol = Solution()
print("Number of distinct subsequences:", sol.numDistinct(s, t))  # Output: 5


# | Aspect               | Value                      |
# | -------------------- | -------------------------- |
# | **Algorithm Type**   | Brute-Force Recursion      |
# | **Approach**         | DFS without Memoization    |
# | **Time Complexity**  | O(2^m)                     |
# | **Space Complexity** | O(m) recursion stack       |
# | **Use Case**         | Understand recursion logic |
