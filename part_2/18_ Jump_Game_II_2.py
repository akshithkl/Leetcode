class Solution:
    def jump(self, nums) -> int:
        n = len(nums)
        dp = [float('inf')] * n
        dp[0] = 0

        for i in range(1, n):
            for j in range(i):
                if j + nums[j] >= i:
                    dp[i] = min(dp[i], dp[j] + 1)

        return dp[-1]

nums = [2,3,1,1,4]
print(Solution().jump(nums))
# | Aspect               | Value                               |
# | -------------------- | ----------------------------------- |
# | **Time Complexity**  | `O(n²)`                             |
# | **Space Complexity** | `O(n)` (for `dp[]`)                 |
# | **Algorithm**        | Dynamic Programming                 |
# | **Technique**        | Bottom-Up Tabulation                |
# | **Optimized?**       | ❌ Not optimal for large input sizes |
