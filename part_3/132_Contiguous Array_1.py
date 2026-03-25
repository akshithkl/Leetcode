class Solution:
    def findMaxLength(self, nums) -> int:
        prefix_sum = 0
        max_len = 0
        
        hashmap = {0: -1}  
        for i in range(len(nums)):
            if nums[i] == 0:
                prefix_sum -= 1
            else:
                prefix_sum += 1

            if prefix_sum in hashmap:
                max_len = max(max_len, i - hashmap[prefix_sum])
            else:
                hashmap[prefix_sum] = i

        return max_len

nums = [0,1,1,1,1,1,0,0,0]
s = Solution()
print(s.findMaxLength(nums))







# | Aspect               | Value                                      |
# | -------------------- | ------------------------------------------ |
# | **Problem Type**     | Array + Prefix Sum Problem                 |
# | **Array Type**       | Binary Array (0s and 1s)                   |
# | **Algorithm**        | Prefix Sum with HashMap (Dictionary)       |
# | **Approach**         | Convert 0 → -1, find longest sum = 0 subarray |
# | **Technique**        | Running Sum + First Occurrence Mapping     |
# | **Time Complexity**  | O(n)                                       |
# | **Space Complexity** | O(n)                                       |