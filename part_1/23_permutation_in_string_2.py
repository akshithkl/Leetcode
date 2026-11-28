class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_count = [0] * 26
        s2_count = [0] * 26

        for i in range(len(s1)):
            s1_count[ord(s1[i]) - ord("a")] += 1
        
        l = 0
        for r in range(len(s2)):
            s2_count[ord(s2[r]) - ord("a")] += 1

            if r - l + 1 > len(s1):
                s2_count[ord(s2[l]) - ord("a")] -= 1
                l += 1


            if r - l + 1 == len(s1):
                if s1_count == s2_count:
                    return True
        
        return False

sol = Solution()

s1 = "ab"
s2 = "eidbaooo"

print(sol.checkInclusion(s1, s2)) 