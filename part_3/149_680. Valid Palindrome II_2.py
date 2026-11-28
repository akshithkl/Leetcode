class Solution:
    def validPalindrome(self, s: str) -> bool:

        left = 0
        right = len(s) - 1

        for i in range(len(s) // 2):

            if s[left] != s[right]:

                # Option 1: Skip the left character
                l1 = left + 1
                r1 = right
                flag1 = True

                for j in range((r1 - l1 + 1) // 2):
                    if s[l1] != s[r1]:
                        flag1 = False
                        break

                    l1 += 1
                    r1 -= 1

                # Option 2: Skip the right character
                l2 = left
                r2 = right - 1
                flag2 = True

                for j in range((r2 - l2 + 1) // 2):
                    if s[l2] != s[r2]:
                        flag2 = False
                        break

                    l2 += 1
                    r2 -= 1

                return flag1 or flag2

            left += 1
            right -= 1

        return True


s = "abfefgba"
sol = Solution()
print(sol.validPalindrome(s))