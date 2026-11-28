class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)

        def isPalindrome(left, right):
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True

        def dfs(start):
            if start == n:
                return -1   # No cut needed after the last substring

            ans = float("inf")

            for end in range(start, n):
                if isPalindrome(start, end):
                    ans = min(ans, 1 + dfs(end + 1))

            return ans

        return dfs(0)


s = "aab"
sol = Solution()
print(sol.minCut(s))