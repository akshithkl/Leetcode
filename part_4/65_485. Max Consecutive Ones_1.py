class Solution:
    def findMaxConsecutiveOnes(self, nums) -> int:
        count = 0
        maxLn = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                count += 1
            else:
                maxLn = max(maxLn, count)
                count = 0
        
        maxLn = max(maxLn, count)

        return maxLn
    
nums = [1,1,0,1,1,1]
sol = Solution()
print(sol.findMaxConsecutiveOnes(nums))

# | Aspect               | Value                                |
# | -------------------- | ------------------------------------ |
# | **Problem Type**     | Array Traversal                      |
# | **Array Type**       | Binary Array (contains only 0 and 1) |
# | **Algorithm**        | Linear Scan                          |
# | **Approach**         | Count consecutive 1s and reset on 0  |
# | **Technique**        | Running Count / Counter Pattern      |
# | **Time Complexity**  | O(n)                                 |
# | **Space Complexity** | O(1)                                 |
