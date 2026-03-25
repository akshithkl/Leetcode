class Solution:
    def maxRepeating(self, sequence: str, word: str) -> int:
        n, m = len(sequence), len(word)
        dp = [0] * n   # dp[i] = max repetitions ending at i
        ans = 0

        for i in range(n):
            if i >= m - 1 and sequence[i-m+1 : i+1] == word:
                dp[i] = 1
                if i - m >= 0:
                    dp[i] += dp[i-m]
            ans = max(ans, dp[i])
        
        return ans

sequence = "ababc"
word = "ab"
print(Solution().maxRepeating(sequence, word))

# | Aspect                  | Details                                   |
# | ----------------------- | ----------------------------------------- |
# | **Algorithm Technique** | Dynamic Programming (Bottom-Up Iterative) |
# | **Time Complexity**     | **O(n · m)** (substring check each step)  |
# | **Space Complexity**    | **O(n)** (DP array)                       |
