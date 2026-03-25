class Solution:
    def moveZeroes(self, nums):
        temp = []  # Step 1: store all non-zero numbers

        # Step 2: collect all non-zero elements
        for num in nums:
            if num != 0:
                temp.append(num)

        # Step 3: count zeros
        zeros = len(nums) - len(temp)

        # Step 4: add zeros at the end
        temp.extend([0] * zeros)

        # Step 5: copy elements back to original array (in-place)
        for i in range(len(nums)):
            nums[i] = temp[i]


nums = [0, 1, 0, 3, 12]
sol = Solution()
sol.moveZeroes(nums)
print(nums)  # Output: [1, 3, 12, 0, 0]

# Time: O(n) — two passes through the array
# Space: O(n) — extra space for the temporary list

