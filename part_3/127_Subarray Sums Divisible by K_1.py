class Solution:
    def subarraysDivByK(self, nums, k: int) -> int:
        remainder_count = {0:1}
        prefix_sum = 0
        count = 0
        
        for num in nums:
            
            prefix_sum += num
            remainder = prefix_sum % k
            
            if remainder in remainder_count:
                count += remainder_count[remainder]
            
            if remainder in remainder_count:
                remainder_count[remainder] += 1
            else:
                remainder_count[remainder] = 1
        
        return count

nums = [4,5,0,-2,-3,1]
k = 5
obj = Solution()
print(obj.subarraysDivByK(nums, k))  # Output: 7

# | Aspect               | Value                                      |
# | -------------------- | ------------------------------------------ |
# | **Problem Type**     | Array / Prefix Sum                         |
# | **Array Type**       | Subarray Sum Problem                       |
# | **Algorithm**        | Prefix Sum + Hash Map                      |
# | **Approach**         | Track prefix sum remainders frequency      |
# | **Technique**        | Prefix Modulo Counting                     |
# | **Time Complexity**  | O(n)                                       |
# | **Space Complexity** | O(k)                                       |