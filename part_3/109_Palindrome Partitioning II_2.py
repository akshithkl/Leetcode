class Solution:
    def minCut(self, s: str) -> int:
        
        def isPalindrome(l, r):
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True
        
        def dfs(start):
            if start == len(s):
                return -1   # no cut needed after last partition
            
            min_cut = float('inf')
            
            for end in range(start, len(s)):
                if isPalindrome(start, end):
                    min_cut = min(min_cut, 1 + dfs(end + 1))
            
            return min_cut
        
        return dfs(0)

# s = "aababaab"
s = "aaa"
print(Solution().minCut(s))  # Output: 1

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Palindrome Partitioning      |
# | **Array Type**       | String                       |
# | **Algorithm**        | Backtracking                 |
# | **Approach**         | Recursive DFS                |
# | **Technique**        | Palindrome Check             |
# | **Time Complexity**  | O(n * 2^n)                   |
# | **Space Complexity** | O(n)                         |