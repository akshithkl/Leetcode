class Solution:
    def countMajoritySubarrays(self, nums, target: int) -> int:
        count = 0
        n = len(nums)
        
        for i in range(n):
            for j in range(i, n):
                sub = nums[i:j+1]
                if sub.count(target) > len(sub) // 2:  # majority condition
                    count += 1
        return count
nums = [1, 2, 2, 3]
target = 2
# nums = [1,1,1,1]
# target = 1
solution = Solution()
print(solution.countMajoritySubarrays(nums, target))



# class Solution:
#     def countMajoritySubarrays(self, nums, target: int) -> int:
#         count = 0
     
#         for i in range(len(nums)):
#             for j in range(len(nums)):
#                 if i + j <= len(nums):

#                     if target in nums[j:j+i]:
#                         count += 1
#         return count


# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Brute Force                                      |
# | **Technique**           | Subarray Enumeration                             |
# | **Data Structure Used** | Array                                            |
# | **Time Complexity**     |  O(n^3)                                          |
# | **Space Complexity**    |  O(1)                                            |
