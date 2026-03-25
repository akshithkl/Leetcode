class Solution:
    def reverseWords(self, s: str) -> str:
        chars = list(s)
        left = 0
        
        for right in range(len(chars) + 1):
            if right == len(chars) or chars[right] == ' ':
                chars[left:right] = reversed(chars[left:right])
                left = right + 1
                
        return "".join(chars)

s = "Let's take LeetCode contest"
solution = Solution()
print(solution.reverseWords(s))

# | Aspect               | Value                               |
# | -------------------- | ----------------------------------- |
# | **Problem Type**     | String Manipulation                 |
# | **Array Type**       | String (space-separated words)      |
# | **Algorithm**        | Iterative Traversal + Substring Reverse |
# | **Approach**         | Detect word boundary → Reverse part |
# | **Technique**        | Two Pointer on String               |
# | **Time Complexity**  | O(n)                                |
# | **Space Complexity** | O(n) (because string → list)        |