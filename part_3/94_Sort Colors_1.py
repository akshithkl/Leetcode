class Solution:
    def sortColors(self, nums):
        low = 0
        mid = 0
        high = len(nums) - 1
        
        while mid <= high:
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1
            else:  # nums[mid] == 2
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1

nums = [2, 0, 2, 1, 1, 0]
sol = Solution()
sol.sortColors(nums)
print(nums)



# | **Aspect**            | **Value**                                                                 |
# | --------------------- | ------------------------------------------------------------------------- |
# | **Algorithm**         | Dutch National Flag Algorithm                                             |
# | **Approach**          | Use three pointers (low, mid, high) to place 0s, 1s, and 2s in one pass  |
# | **Technique**         | Three-Pointer Technique / In-place Partitioning                          |
# | **Time Complexity**   | `O(n)` (Single pass traversal of the array)                               |
# | **Space Complexity**  | `O(1)` (In-place sorting, no extra space used)                            |
