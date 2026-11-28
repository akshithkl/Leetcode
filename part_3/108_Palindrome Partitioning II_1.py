class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        cut = [i for i in range(n)]   # worst case: cut at every character
        
        for i in range(n):
            
            # Odd length palindrome
            l = r = i
            while l >= 0 and r < n and s[l] == s[r]:
                if l == 0:
                    cut[r] = 0
                else:
                    cut[r] = min(cut[r], cut[l-1] + 1)
                l -= 1
                r += 1
            
            # Even length palindrome
            l, r = i, i+1
            while l >= 0 and r < n and s[l] == s[r]:
                if l == 0:
                    cut[r] = 0
                else:
                    cut[r] = min(cut[r], cut[l-1] + 1)
                l -= 1 
                r += 1
        
        return cut[n-1]
    
s = "aababaab"
# s = "aab"
print(Solution().minCut(s))  # Output: 1


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Palindrome Partitioning      |
# | **Array Type**       | String                       |
# | **Algorithm**        | Dynamic Programming          |
# | **Approach**         | Expand Around Centers        |
# | **Technique**        | Palindrome Check             |
# | **Time Complexity**  | O(n^2)                       |
# | **Space Complexity** | O(n)                         |
