class Solution:
    def lengthOfLongestSubstring(self, s):
       i = 0
       visited = {}
       result = 0
       for j in range(len(s)):
        if s[j] in visited:
            i = max(visited[s[j]],i)
        
        result = max(j -i + 1,result)
        visited[s[j]] = j+1
       return result
   
s = Solution()
print(s.lengthOfLongestSubstring("abcadcbb"))
 

s = Solution()
print(s.lengthOfLongestSubstring("bbabba"))

# sliding window

# | Complexity         | Value  | Reason                                         |
# | ------------------ | ------ | ---------------------------------------------- |
# | Time               | O(n)   | Single pass through the string                 |
# | Space              | O(min(m,n)) | m = size of charset, n = size of string      |
# |Algorithm          | Sliding Window                                   |
# |Approach         | Two Pointers                                      |
# |Technique        | Hash Map                                          |
