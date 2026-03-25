class Solution:
    def minCost(self, nums1: list[int], nums2: list[int]) -> int:
        n = len(nums1)
        swaps = 0

        nums1 = nums1[:]   # copy to avoid modifying original

        for i in range(n):
            if nums1[i] != nums2[i]:

                # try to find matching element to swap
                found = False
                for j in range(i+1, n):

                    if nums1[j] == nums2[i]:
                        # swap
                        nums1[i], nums1[j] = nums1[j], nums1[i]
                        swaps += 1
                        found = True
                        break

                if not found:
                    return -1

        return swaps
    
nums1 = [3,4,3,4,4,4]
nums2 = [40,30,40,30,40,40]
obj = Solution()
print(obj.minCost(nums1, nums2))

# | Aspect               | Value                                   |
# | -------------------- | --------------------------------------- |
# | **Problem Type**     | Greedy + Brute Force                    |
# | **Array Type**       | Unsorted Arrays                         |    
# | **Algorithm**        | Brute Force Swapping                    |
# | **Approach**         | Iterate + Swap if Mismatch              |
# | **Technique**        | Nested Loops for Matching               |
# | **Time Complexity**  | O(n^2)                                  |
# | **Space Complexity** | O(n) (for copy of nums1)                 |