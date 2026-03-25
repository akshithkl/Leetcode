class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n, m = len(word1), len(word2)
        memo = {}

        def dfs(i, j):
            # Base case: one string is finished
            if i == n:  # word1 finished → insert remaining word2
                return m - j
            if j == m:  # word2 finished → delete remaining word1
                return n - i

            if (i, j) in memo:
                return memo[(i, j)]

            if word1[i] == word2[j]:
                memo[(i, j)] = dfs(i + 1, j + 1)
            else:
                insert = 1 + dfs(i, j + 1)
                delete = 1 + dfs(i + 1, j)
                replace = 1 + dfs(i + 1, j + 1)
                memo[(i, j)] = min(insert, delete, replace)

            return memo[(i, j)]

        return dfs(0, 0)


word1 = "abcdef"
word2 = "azced"
print(Solution().minDistance(word1, word2))  # Output: 3 (replace 'b'->'z', 'f'->'d', insert 'e')

# | Aspect               | Complexity        |
# | -------------------- | ----------------- |
# | **Time Complexity**  | O(n * m)          |
# | **Space Complexity** | O(n * m)          |
# Edit Distance Problem
#  dp edit distance dp