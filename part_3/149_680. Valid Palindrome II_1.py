class Solution:
    def validPalindrome(self, s: str) -> bool:

        left = 0
        right = len(s) - 1
        while left < right:
            if s[left] != s[right]:
                return self.check(s, left+1, right) or self.check(s, left, right - 1)
            
            left += 1
            right -= 1
        return True

    def check(self, s, left,right):
        while left < right:
            if s[left] != s[right]:
                return False
            
            left += 1
            right -= 1
        
        return True

# s = "abca"
s = "abfefgba"
sol = Solution()
print(sol.validPalindrome(s))  # Output: True


# | Aspect               | Value                                         |
# | -------------------- | --------------------------------------------- |
# | **Problem Type**     | String / Two Pointer Problem                  |
# | **Array Type**       | Character Array (String)                      |
# | **Algorithm**        | Two Pointer Traversal                         |
# | **Approach**         | Compare from both ends and allow one deletion |
# | **Technique**        | Greedy + Helper Palindrome Check              |
# | **Time Complexity**  | **O(n)**                                      |
# | **Space Complexity** | **O(1)**                                      |

         