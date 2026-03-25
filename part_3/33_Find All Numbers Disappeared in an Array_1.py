class Solution:
    def findDisappearedNumbers(self, nums):
        for num in nums:
            index = abs(num) - 1
            nums[index] = -abs(nums[index])
            
        res = []
        for i in range(len(nums)):
            if nums[i] > 0:
                res.append(i + 1)
        return res
    
nums = [4,3,2,7,8,2,3,1]
solution = Solution()
print(solution.findDisappearedNumbers(nums))  # Output: [5, 6]

# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | In-Place Modification                            |
# | **Technique**           | Index Marking                                    |
# | **Data Structure Used** | List                                             |
# | **Time Complexity**     |  O(n)                                            |
# | **Space Complexity**    |  O(1) (excluding output list)                    |

# In-place marking using negative signs
