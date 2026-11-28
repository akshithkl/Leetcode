class Solution:
    def nextPermutation(self, nums) -> None:
        n = len(nums)
        i = n - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1

        if i >= 0:
            j = n - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]

        left, right = i + 1, n - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

nums = [1, 3, 2]
s = Solution()
s.nextPermutation(nums)
print(nums)  # Output should be [1, 3, 2]

# | Aspect               | Value                                   |
# | -------------------- | --------------------------------------- |
# | **Problem Type**     | Array Manipulation / Permutation        |
# | **Array Type**       | Unsorted Integer Array                  |
# | **Algorithm**        | Lexicographical Permutation Algorithm   |
# | **Approach**         | Find pivot → Swap → Reverse suffix      |
# | **Technique**        | Two Pointers + Greedy                   |
# | **Time Complexity**  | O(n)                                    |
# | **Space Complexity** | O(1) (In-place modification)            |