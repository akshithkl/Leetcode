class Solution:
    def wiggleMaxLength(self, nums):

        # If array has 0 or 1 element
        # then answer is array length itself
        if len(nums) < 2:
            return len(nums)

        # up   -> longest wiggle subsequence
        #         ending with positive difference
        #
        # down -> longest wiggle subsequence
        #         ending with negative difference
        up = 1
        down = 1

        # Traverse array from index 1
        for i in range(1, len(nums)):

            # Current number is greater than previous
            # Means positive difference
            #
            # So extend previous "down" sequence
            if nums[i] > nums[i - 1]:
                up = down + 1

            # Current number is smaller than previous
            # Means negative difference
            #
            # So extend previous "up" sequence
            elif nums[i] < nums[i - 1]:
                down = up + 1

            # If equal, ignore
            # because wiggle needs positive/negative change

        # Return maximum wiggle length
        return max(up, down)

nums = [1,7,4,9,2,5]
s = Solution()
print(s.wiggleMaxLength(nums))  # Output: 6
    


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Greedy / Dynamic Programming |
# | **Array Type**       | Alternating Sequence         |
# | **Algorithm**        | Greedy                       |
# | **Approach**         | Track up and down wiggles    |
# | **Technique**        | Compare adjacent differences |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(1)                         |
