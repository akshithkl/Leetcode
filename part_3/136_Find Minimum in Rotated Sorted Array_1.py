class Solution:
    def findMin(self, nums) -> int:
        n = len(nums)
        l = 0
        r = n - 1

        while r > l:
            mid = l + (r - l) // 2
            if nums[mid] <= nums[r]:
                r = mid
            else:
                l = mid + 1

        return nums[l]


# nums = [4,5,6,7,0,1,2]
nums = [1]
s = Solution()
print(s.findMin(nums))


# | Aspect               | Value                                                                   |
# | -------------------- | ----------------------------------------------------------------------- |
# | **Problem Type**     | Search / Binary Search / Array Problem                                  |
# | **Array Type**       | Rotated Sorted Array (ascending order, rotated at unknown pivot)        |
# | **Algorithm**        | Binary Search                                                           |
# | **Approach**         | Compare middle element with rightmost element to decide the search side |
# | **Technique**        | Divide and Conquer (Binary Search)                                      |
# | **Time Complexity**  | O(log n) – because each step halves the search space                    |
# | **Space Complexity** | O(1) – constant extra space                                             |