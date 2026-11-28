class Solution:
    def getConcatenation(self, nums):
        ans = []

        for i in range(2):
            for n in nums:
                ans.append(n)
        
        return ans


nums = [1,3,2,1]    
sol = Solution()
print(sol.getConcatenation(nums))

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |   
# | **Problem Type**     | Array Manipulation           |
# | **Array Type**       | 1D Integer Array             |
# | **Algorithm**        | Linear Traversal             |
# | **Approach**         | Iterative Copying            |
# | **Technique**        | Simulation / Array Construction |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(n)                         |
