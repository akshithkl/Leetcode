class Solution:
    def findTargetSumWays(self, nums, target: int) -> int:
        n = len(nums)
        total = sum(nums)

        if abs(target) > total:
            return 0

        offset = total
        dp = [[-1] * (2 * total + 1) for _ in range(n)]

        def solve(i, curr_sum):
            if i == n:
                return 1 if curr_sum == target else 0

            index = curr_sum + offset

            if dp[i][index] != -1:
                return dp[i][index]

            plus = solve(i + 1, curr_sum + nums[i])
            minus = solve(i + 1, curr_sum - nums[i])

            dp[i][index] = plus + minus

            return dp[i][index]

        return solve(0, 0)

nums = [1, 1, 1, 1, 1]
target = 3
print(Solution().findTargetSumWays(nums, target))


# | Aspect               | Value                       |
# | -------------------- | --------------------------- |
# | **Algorithm**        | Recursive Backtracking      |
# | **Approach**         | Try all combinations of +/- |
# | **Technique**        | Brute-force recursion       |
# | **Time Complexity**  | O(2^n)                      |
# | **Space Complexity** | O(n) (due to recursion)     |
