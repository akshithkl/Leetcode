
class Solution:
    def canCross(self, stones):
        n = len(stones)

        if n == 1:
            return True

        dp = [[False] * (n + 1) for _ in range(n)]

        # Initial state
        dp[0][0] = True

        # Traverse each stone
        for i in range(n):
            for k in range(n + 1):

                if not dp[i][k]:
                    continue

                # Try three possible jumps
                for jump in [k - 1, k, k + 1]:

                    if jump <= 0:
                        continue

                    next_position = stones[i] + jump

                    # Search for the next stone
                    for j in range(i + 1, n):

                        if stones[j] == next_position:

                            dp[j][jump] = True

                            if j == n - 1:
                                return True

                            break

        return False


stones = [0, 1, 3, 5, 6, 8, 12, 17]

print(Solution().canCross(stones))