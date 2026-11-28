class Solution:
    def findAnagrams(self, s: str, p: str):
        res = []
        
        if len(p) > len(s):
            return res
        
        p_count = [0] * 26
        window = [0] * 26
        
        for ch in p:
            p_count[ord(ch) - ord('a')] += 1

        for i in range(len(p)):
            window[ord(s[i]) - ord('a')] += 1
        

        if window == p_count:
            res.append(0)
        
        for i in range(len(p), len(s)):
            window[ord(s[i]) - ord('a')] += 1
            
            window[ord(s[i - len(p)]) - ord('a')] -= 1

            if window == p_count:
                res.append(i - len(p) + 1)
        
        return res

s = "cbaebabacd"
p = "abc"
sol = Solution()
print(sol.findAnagrams(s, p))


# | Aspect               | Value                                    |
# | -------------------- | ---------------------------------------- |
# | **Problem Type**     | String / Sliding Window                  |
# | **Array Type**       | Fixed-size Frequency Array (size 26)     |
# | **Algorithm**        | Sliding Window                           |
# | **Approach**         | Two Pointers (Window Expansion & Shrink) |
# | **Technique**        | Frequency Count (Character Mapping)      |
# | **Time Complexity**  | O(n)                                     |
# | **Space Complexity** | O(1)                                     |
