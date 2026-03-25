class Solution:
    def searchRange(self, nums, target: int):

        def findFirst(nums, target):
            low, high = 0, len(nums) - 1
            first = -1
            
            while low <= high:
                mid = (low + high) // 2
                
                if nums[mid] == target:
                    first = mid
                    high = mid - 1   # search left
                elif nums[mid] < target:
                    low = mid + 1
                else:
                    high = mid - 1
                    
            return first
        
        def findLast(nums, target):
            low, high = 0, len(nums) - 1
            last = -1
            
            while low <= high:
                mid = (low + high) // 2
                
                if nums[mid] == target:
                    last = mid
                    low = mid + 1   # search right
                elif nums[mid] < target:
                    low = mid + 1
                else:
                    high = mid - 1
                    
            return last
        
        return [findFirst(nums, target), findLast(nums, target)]

nums = [5,7,7,8,8,10]
target = 8
s = Solution()
print(s.searchRange(nums, target))


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     |                     |
# | **Array Type**       |        |
# | **Algorithm**        |               |
# | **Approach**         |          |
# | **Technique**        | |
# | **Time Complexity**  |                        |
# | **Space Complexity** |                     |
