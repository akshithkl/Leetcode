class Solution:
    def countMajoritySubarrays(self, nums, target: int) -> int:
        count = 0
        n = len(nums)
        
        for i in range(n):
            target_count = 0  # keep track of how many targets seen so far
            total = 0         # total elements in current subarray
            for j in range(i, n):
                total += 1
                if nums[j] == target:
                    target_count += 1
                if target_count > total // 2:
                    count += 1
        return count

nums = [1, 2, 2, 3]
target = 2
solution = Solution()
print(solution.countMajoritySubarrays(nums, target))  # Output: 4

# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Optimized Brute Force                            |
# | **Technique**           | Subarray Enumeration with Running Counts         |
# | **Data Structure Used** | Array                                            |
# | **Time Complexity**     |  O(n^2)                                          |
# | **Space Complexity**    |  O(1)                                            |

# Optimized brute force with running counts to avoid repeated counting

