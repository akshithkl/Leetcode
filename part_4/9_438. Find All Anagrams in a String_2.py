class Solution:
    def findAnagrams(self, s: str, p: str):
        res = []
        k = len(p)
        
        sorted_p = sorted(p)
        
        for i in range(len(s) - k + 1):
            substring = s[i:i+k]
            
            if sorted(substring) == sorted_p:
                res.append(i)
        
        return res

s = "cbaebabacd"
p = "abc"
sol = Solution()
print(sol.findAnagrams(s, p))

# | Aspect               | Value                          |
# | -------------------- | ------------------------------ |
# | **Problem Type**     | String / Brute Force           |
# | **Array Type**       | Dynamic Substring Array        |
# | **Algorithm**        | Substring Generation + Sorting |
# | **Approach**         | Check All Possible Windows     |
# | **Technique**        | Sorting & Comparison           |
# | **Time Complexity**  | O(n * k log k)                 |
# | **Space Complexity** | O(k)                           |
