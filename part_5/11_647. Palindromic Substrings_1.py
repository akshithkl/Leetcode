class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        dp = [[False] * n for _ in range(n)]
        count = 0

        for length in range(1, n + 1):

            for i in range(n - length + 1):
                j = i + length - 1

                if s[i] == s[j]:

                    if length <= 2:
                        dp[i][j] = True

                    else:
                        dp[i][j] = dp[i + 1][j - 1]

                if dp[i][j]:
                    count += 1

        return count

s = "aaba"
print(Solution().countSubstrings(s))

# interval dp