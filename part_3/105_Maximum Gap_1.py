class Solution:
    def maximumGap(self, nums):
        if len(nums) < 2:
            return 0
        
        min_val = min(nums)
        max_val = max(nums)
        n = len(nums)
        
        if min_val == max_val:
            return 0
        
        # Calculate bucket size using integer math
        gap = (max_val - min_val + (n - 2)) // (n - 1)
        
        bucket_min = [float('inf')] * (n - 1)
        bucket_max = [float('-inf')] * (n - 1)
        
        # Fill buckets
        for num in nums:
            if num == min_val or num == max_val:
                continue
            
            index = (num - min_val) // gap
            bucket_min[index] = min(bucket_min[index], num)
            bucket_max[index] = max(bucket_max[index], num)
        
        # Compute max gap
        max_gap = 0
        previous = min_val
        
        for i in range(n - 1):
            if bucket_min[i] == float('inf'):
                continue
            
            max_gap = max(max_gap, bucket_min[i] - previous)
            previous = bucket_max[i]
        
        max_gap = max(max_gap, max_val - previous)
        
        return max_gap
    
nums = [1,3,100]
obj = Solution()
print(obj.maximumGap(nums))  

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Array Manipulation           |
# | **Algorithm**        | Bucket Sort + Iteration      |
# | **Data Structure**   | Arrays for buckets, Integer variables for tracking min and max values |
# | **Goal**             | Find the maximum gap between successive elements in the sorted form of the input array. |
# | **Time Complexity**  | O(n)                         |   
# | **Space Complexity** | O(n)                         |   