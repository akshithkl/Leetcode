class Solution:
    def partition(self, s: str):
        part = []
        res = []
        cut = 0

        
        def isPalindrome(s,l,r):
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1 
            return True
        

        def dfs(i):
            if i >= len(s):
                res.append(part.copy())
                return res
            
            for j in range(i, len(s)):
                if isPalindrome(s, i, j):
                    part.append(s[i:j+1])
                    dfs(j+1)
                    part.pop()


            
        dfs(0)    
        return res





sol = Solution()
print(sol.partition("aab"))


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Palindrome Partitioning      |
# | **Array Type**       | String                       |
# | **Algorithm**        | Backtracking                 |
# | **Approach**         | Recursive DFS                |
# | **Technique**        | Palindrome Check             |
# | **Time Complexity**  | O(2^n * n)                   |
# | **Space Complexity** | O(n * 2^n)                   |



        