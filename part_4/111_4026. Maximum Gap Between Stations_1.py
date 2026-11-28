class Solution:
    def maximumGap(self, skill: str, station: str) -> int:
        n = len(skill)

        if n == 1:
            return 0

        # left[i] = earliest position of skill[i]
        left = [0] * n

        j = 0

        for i in range(n):
            while station[j] != skill[i]:
                j += 1

            left[i] = j
            j += 1

        ans = 0

        # Match skill from right to left
        j = len(station) - 1

        for i in range(n - 1, 0, -1):
            while station[j] != skill[i]:
                j -= 1

            # skill[i] is as far right as possible
            # skill[i-1] is as far left as possible
            ans = max(ans, j - left[i - 1])

            j -= 1

        return ans


skill = "xyz"
station = "xyzz"

print(Solution().maximumGap(skill, station))