class Solution:
    def maxLength(self, arr):
        
        # remove strings having duplicate characters inside them
        # arr = [s for s in arr if len(set(s)) == len(s)]
        
        new_arr = []
        for s in arr:
            if len(set(s)) == len(s):
                new_arr.append(s)
        
        self.ans = 0
        
        def backtrack(start, current):
            # update max length
            self.ans = max(self.ans, len(current))
            
            for i in range(start, len(new_arr)):
                # check uniqueness
                if set(new_arr[i]) & set(current):
                    continue
                
                backtrack(i + 1, current + new_arr[i])
        
        backtrack(0, "")
        return self.ans

arr = ["un","iq","ue"]
# arr = ["aa","bb"]
sol = Solution()
print(sol.maxLength(arr))


# | Aspect           | Value                    |
# | ---------------- | ------------------------ |
# | Problem Type     | Backtracking / Recursion |
# | Technique        | Subsequence Generation   |
# | Time Complexity  | O(2ⁿ * L)                |
# | Space Complexity | O(n) recursion stack     |
