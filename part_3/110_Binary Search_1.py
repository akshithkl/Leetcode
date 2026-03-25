class Solution:
    def search(self, nums, target):
        n = len(nums) - 1 
        start = 0 
        end = n 

        while start <= end:
            mid = start + (end - start) // 2

            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                start = mid + 1
            else:
                end = mid - 1
        return -1
            
            
            
nums = [-1,0,3,5,9,12]
target = 0
s = Solution()
print(s.search(nums, target))
            



# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Binary Search                |
# | **Array Type**       | Sorted Array                 |
# | **Algorithm**        | Binary Search                |
# | **Approach**         | Iterative                    |
# | **Technique**        | Divide and Conquer           |
# | **Time Complexity**  | O(log n)                     |
# | **Space Complexity** | O(1)                         |
