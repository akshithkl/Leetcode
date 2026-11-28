class Solution:
    def maxCoins(self, nums):
        nums = [1] + nums + [1]
        n = len(nums)

        dp = [[0] * n for _ in range(n)]

        # Fill diagonal by diagonal
        for length in range(2, n):

            for left in range(n - length):

                right = left + length

                for k in range(left + 1, right):

                    coins = (
                        dp[left][k]
                        + nums[left] * nums[k] * nums[right]
                        + dp[k][right]
                    )

                    dp[left][right] = max(
                        dp[left][right],
                        coins
                    )

        # Print DP grid
        # for row in dp:
        #     print(row)

        return dp[0][n - 1]

nums = [3,1,5,8]
print(Solution().maxCoins(nums)) 

# | **Aspect**           | **Details**                                                                               |
# | -------------------- | ----------------------------------------------------------------------------------------- |
# | **Approach**         | Bottom-Up Interval DP                                                                     |
# | **State**            | `dp[left][right]` → Max coins from bursting balloons between `left` & `right` (exclusive) |
# | **Base Case**        | `dp[left][left+1] = 0` (no balloons in between)                                           |
# | **Filling Order**    | Increasing subarray length                                                                |
# | **Number of States** | `O(n²)`                                                                                   |
# | **Work per State**   | `O(n)` (looping over `k`)                                                                 |
# | **Time Complexity**  | **O(n³)**                                                                                 |
# | **Space Complexity** | **O(n²)**                                                                                 |
