class Solution:
    def longestConsecutive(self, nums) -> int:
        numSet = set(nums)
        longest = 0

        for num in numSet:
            if num - 1 not in numSet: 
                curr = num
                length = 1

                while curr + 1 in numSet:
                    curr += 1
                    length += 1

                longest = max(longest, length)

        return longest

nums = [100,4,200,1,3,2]
sol = Solution()
print(sol.longestConsecutive(nums))



# Longest Consecutive Sequence
# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Hashing                                                                  |
# | **Approach**          | Sequence Building from Sequence Starts                                  |
# | **Technique**         | Set Usage and Iteration                                                  |
# | **Time Complexity**   | `O(n)` (where n is the number of elements in the input array)            |
# | **Space Complexity**  | `O(n)` (for the set storing unique elements)                             |
