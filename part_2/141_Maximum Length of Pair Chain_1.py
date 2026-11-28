class Solution:
    def findLongestChain(self, pairs) -> int:
        pairs.sort(key=lambda x: x[0])
        n = len(pairs)

        # Step 2: Initialize DP array
        dp = [1] * n   # At least each pair itself forms a chain of length 1

        # Step 3: Build DP table
        for i in range(n):
            for j in range(i):
                if pairs[j][1] < pairs[i][0]:   # condition: chain link possible
                    dp[i] = max(dp[i], dp[j] + 1)

        # Step 4: Answer is the max in dp
        return max(dp)

# pairs = [[1,2],[2,3],[3,4]]
pairs = [[1, 2], [7, 8], [4, 5]]
print(Solution().findLongestChain(pairs))  # Output: 2

# | **Aspect**             | **Details**                                                                       |
# | ---------------------- | --------------------------------------------------------------------------------- |
# | **Algorithm**          | Dynamic Programming (1D)                                                          |
# | **Approach/Technique** | Longest Increasing Subsequence (LIS) variation                                    |
# | **Time Complexity**    | **O(n²)** where n is the number of
# | **Space Complexity**   | **O(n)** for the DP array                                                          |
# | **Key Idea**           | Sort pairs by first element, then use DP to find longest chain based on second elements |
