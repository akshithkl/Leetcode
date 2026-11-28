
class Solution:
    def minInsertions(self, s: str) -> int:
        n = len(s)

        def solve(i, j):

            # Base case
            if i >= j:
                return 0

            # Matching characters
            if s[i] == s[j]:
                return solve(i + 1, j - 1)

            # Mismatch: try both possibilities
            return 1 + min(
                solve(i + 1, j),
                solve(i, j - 1)
            )

        return solve(0, n - 1)

s = "mbadm"
print(Solution().minInsertions(s))


# Time: Exponential, O(2ⁿ) upper bound
# Space: O(n) recursion stack