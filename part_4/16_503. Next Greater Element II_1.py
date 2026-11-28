class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = [-1] * n
        stack = []  # will store indices
        
        for i in range(2 * n):
            while stack and nums[stack[-1]] < nums[i % n]:
                res[stack.pop()] = nums[i % n]
            if i < n:
                stack.append(i) 
        return res

nums = [1, 2, 1]
solution = Solution()
print(solution.nextGreaterElements(nums))  # Output: [2, -1, 2]



# | Aspect               | Value                          |
# | -------------------- | ------------------------------ |
# | Problem Type         | Next Greater Element           |
# | Array Type           | Circular Array                 |
# | Algorithm            | Monotonic Stack               |
# | Approach             | Stack + Double Traversal       |
# | Technique            | Decreasing Stack               |
# | Time Complexity      | O(n)                           |
# | Space Complexity     | O(n)                           |