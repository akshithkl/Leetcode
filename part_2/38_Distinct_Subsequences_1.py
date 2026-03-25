class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        cache = {}

        def dfs(i, j):  
             # If we've matched all characters in t
            if j == len(t):
                return 1
                     
            # If we run out of characters in s
            if i == len(s):
                return 0
            
           
            
            # Check in cache
            if (i, j) in cache:
                return cache[(i, j)]

            # When characters match
            if s[i] == t[j]:
                # Take the character or skip it
                cache[(i, j)] = dfs(i + 1, j + 1) + dfs(i + 1, j)
            else:
                # Skip the character in s
                cache[(i, j)] = dfs(i + 1, j)

            return cache[(i, j)]

        return dfs(0, 0)



s = "babgbag"
t = "bag"
sol = Solution()
print("Number of distinct subsequences:", sol.numDistinct(s, t))  # Output: 5



# | Aspect               | Value                          |
# | -------------------- | ------------------------------ |
# | **Algorithm Type**   | Dynamic Programming (Top-Down) |
# | **Approach**         | DFS + Memoization              |
# | **Time Complexity**  | O(m × n)                       |
# | **Space Complexity** | O(m × n)                       |
# | **Use Case**         | Count subsequences             |