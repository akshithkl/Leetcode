class Solution:
    def findNumberOfLIS(self, nums):
        n = len(nums)
        if n == 0:
            return 0
        
        length = [1] * n   # length[i] = LIS ending at i
        count = [1] * n    # count[i] = number of LIS ending at i
        
        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    
                    # Found longer subsequence
                    if length[j] + 1 > length[i]:
                        length[i] = length[j] + 1
                        count[i] = count[j]
                        
                    
                    # Found another same-length subsequence
                    elif length[j] + 1 == length[i]:
                        count[i] += count[j]
        
        max_len = max(length)
        total = 0
        
        for i in range(n):
            if length[i] == max_len:
                total += count[i]
        
        return total
    
nums = [1,3,5,4,8,7,10,9]
s = Solution()
print(s.findNumberOfLIS(nums))


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Counting / Dynamic‑Programming |
# | **Array Type**       | 1‑D integer array            |
# | **Algorithm**        | Dynamic Programming          |
# | **Approach**         | Bottom‑up DP over indices    |
# | **Technique**        | Nested loops with length & count arrays |
# | **Time Complexity**  | O(n²)                        |
# | **Space Complexity** | O(n)                         |