class Solution:
    def canThreePartsEqualSum(self, arr):
        total = sum(arr)
        if total % 3 != 0:
            return False
        
        target = total // 3
        partitions = 0
        running_sum = 0
        
        for num in arr:
            running_sum += num
            if running_sum == target:
                partitions += 1
                running_sum = 0
        
        return partitions >= 3
    
arr = [0,2,1,-6,6,-7,9,1,2,0,1]
print(Solution().canThreePartsEqualSum(arr))

# | Metric             | Value                      |
# | ------------------ | -------------------------- |
# | Algorithm Approach | Greedy (accumulating sums) |
# | Time Complexity    | **O(n)**                   |
# | Space Complexity   | **O(1)**                   |
