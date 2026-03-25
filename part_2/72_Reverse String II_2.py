class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        s = list(s)  
        for i in range(0, len(s), 2 * k):
            s[i:i+k] = reversed(s[i:i+k])
        return "".join(s)

    
s  = "abcdefg"
k = 2
print(Solution().reverseStr(s, k))


# Algorithm: Greedy + slicing with reversed()
# Time Complexity: O(n) (process each char once)
# Space Complexity: O(n) (list conversion + slice copies)
# In-place: No (string → list → string)
# Category: String manipulation, iterative processing