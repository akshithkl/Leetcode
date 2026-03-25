class Solution:
    def lengthOfLIS(self, nums):
        memo = {}

        # dp(i) = LIS starting from index i
        def dp(i):
            if i in memo:
                return memo[i]

            ans = 1  # at least the element itself

            for j in range(i + 1, len(nums)):
                if nums[i] < nums[j]:
                    ans = max(ans, 1 + dp(j))

            memo[i] = ans
            return ans

        res = 0
        for i in range(len(nums)):
            res = max(res, dp(i))

        return res


# ------------------
nums = [1, 2, 4, 3]
print(Solution().lengthOfLIS(nums))