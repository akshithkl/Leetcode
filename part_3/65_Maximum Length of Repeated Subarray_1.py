class Solution:
    def findLength(self, nums1, nums2):
        n, m = len(nums1), len(nums2)
        memo = {}   # (i, j, count) -> answer

        def dfs(i, j, count):
            # base case
            if i == n or j == m:
                return count

            # memo check
            if (i, j, count) in memo:
                return memo[(i, j, count)]

            ans = count

            # case 1: elements match → extend current subarray
            if nums1[i] == nums2[j]:
                ans = dfs(i + 1, j + 1, count + 1)

            # case 2 & 3: skip one element → reset count
            ans = max(
                ans,
                dfs(i + 1, j, 0),
                dfs(i, j + 1, 0)
            )

            memo[(i, j, count)] = ans
            return ans

        return dfs(0, 0, 0)
    
nums1 = [1,2,3,2,1]
nums2 = [3,2,1,4,7]
sol = Solution()
print(sol.findLength(nums1, nums2))


