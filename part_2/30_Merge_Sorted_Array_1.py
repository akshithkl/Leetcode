class Solution:
    def merge(self, nums1, m, nums2, n):

        for i in range(n):
            nums1[m + i] = nums2[i]
        
        nums1.sort()
        return nums1

nums1 = [1,2,0,0,3,0]
m = 3
nums2 = [2, 5, 6]
n = 3
print(Solution().merge(nums1, m, nums2, n))