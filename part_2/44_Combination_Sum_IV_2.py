class Solution:
    def combinationSum4(self, nums, target: int) -> int:
        n = len(nums)
        dp = [[0] * (target + 1) for _ in range(n)]

        for i in range(n):
            dp[i][0] = 1

        for s in range(1, target + 1):
            for i in range(n):
                num = nums[i]

                if s >= num:
                    for j in range(n):
                        dp[i][s] += dp[j][s - num]

        ans = 0
        for i in range(n):
            ans += dp[i][target]

        return ans


nums = [1, 2, 3]
target = 4

sol = Solution()
print(sol.combinationSum4(nums, target))