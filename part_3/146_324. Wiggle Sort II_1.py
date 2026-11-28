class Solution:
    def wiggleSort(self, nums) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        arr = sorted(nums)
        mid = (n + 1) // 2
        small = arr[:mid][::-1]
        large = arr[mid:][::-1]

        i = 0
        j = 0

        for k in range(n):
            if k % 2 == 0:
                nums[k] = small[i]
                i += 1
            else:
                nums[k] = large[j]
                j += 1

nums = [1,5,1,1,6,4]
s = Solution()
s.wiggleSort(nums)
print(nums)  # Output should be [1, 6, 1, 5, 1, 4]


# | Aspect               | Value                      |
# | -------------------- | -------------------------- |
# | **Problem Type**     | Array Rearrangement        |
# | **Array Type**       | Unsorted array             |
# | **Algorithm**        | Sorting + Two pointers     |
# | **Approach**         | Split small & large halves |
# | **Technique**        | Alternating placement      |
# | **Time Complexity**  | **O(n log n)**             |
# | **Space Complexity** | **O(n)**                   |
