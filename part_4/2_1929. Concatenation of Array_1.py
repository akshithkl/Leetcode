class Solution:
    def getConcatenation(self, nums):
        ans = []

        for x in nums:
            ans.append(x)

        for x in nums:
            ans.append(x)

        return ans

# nums = [1,2,1]
nums = [1,3,2,1]    
sol = Solution()
print(sol.getConcatenation(nums))


# | Aspect               | Value                           |
# | -------------------- | ------------------------------- |
# | **Problem Type**     | Array Manipulation              |
# | **Array Type**       | 1D Integer Array                |
# | **Algorithm**        | Linear Traversal                |
# | **Approach**         | Iterative Copying               |
# | **Technique**        | Simulation / Array Construction |
# | **Time Complexity**  | O(n)                            |
# | **Space Complexity** | O(n)                            |
