class Solution:
    def maximumGap(self, nums) -> int:
        MaxGap = float('-inf')

        if len(nums) <= 1:
            return 0

        sortNums = sorted(nums)

        for i in range(len(nums)-1):
            Gap = sortNums[i+1] - sortNums[i]
            MaxGap = max(MaxGap, Gap)
        
        return MaxGap

nums = [3,6,9,1]
obj = Solution()
print(obj.maximumGap(nums))  # Output: 3 (the maximum gap is between 3 and 6, or between 6 and 9)   

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Array Manipulation           |
# | **Algorithm**        | Sorting + Iteration          |
# | **Data Structure**   | Array for sorted numbers, Integer variable for tracking maximum gap |
# | **Goal**             | Find the maximum gap between successive elements in the sorted form of
# |                         | the input array. |
# | **Time Complexity**  | O(n log n) due to sorting, O(n) for the iteration, overall O(n log n) |  
# | **Space Complexity** | O(n) due to the space used for sorting, O(1) for the iteration, overall O(n) |
