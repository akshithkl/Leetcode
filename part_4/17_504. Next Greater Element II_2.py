class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = [-1] * n
        stack = []  # store values
        
        for i in range(2 * n - 1, -1, -1):
            while stack and stack[-1] <= nums[i % n]:
                stack.pop()
            
            if i < n:
                if stack:
                    res[i] = stack[-1]
            
            stack.append(nums[i % n])
        
        return res

nums = [1, 2, 1]
solution = Solution()
print(solution.nextGreaterElements(nums))  # Output: [2, -1, 2]



# | Aspect               | Value                          |
# | -------------------- | ------------------------------ |
# | Problem Type         | Next Greater Element           |
# | Array Type           | Circular Array                 |
# | Algorithm            | Monotonic Stack               |
# | Approach             | Reverse Traversal + Stack      |
# | Technique            | Decreasing Stack               |
# | Time Complexity      | O(n)                           |
# | Space Complexity     | O(n)                           |