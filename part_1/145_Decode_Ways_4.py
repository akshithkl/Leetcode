class Solution:
    def numDecodings(self, s: str) -> int:

        def solve(i):

            # Reached end successfully
            if i == len(s):
                return 1

            # Leading zero is invalid
            if s[i] == '0':
                return 0

            # Option 1: Take one digit
            ways = solve(i + 1)

            # Option 2: Take two digits
            if i + 1 < len(s):
                num = int(s[i:i+2])

                if 10 <= num <= 26:
                    ways += solve(i + 2)

            return ways

        return solve(0)

s = "11106"
print(Solution().numDecodings(s))