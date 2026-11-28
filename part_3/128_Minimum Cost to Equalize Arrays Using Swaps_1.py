
class Solution:
    def minCost(self, nums1, nums2) -> int:
        mpp = {}

        # count frequency difference
        for num in nums1:
            if num in mpp:
                mpp[num] += 1
            else:
                mpp[num] = 1

        for num in nums2:
            if num in mpp:
                mpp[num] -= 1
            else:
                mpp[num] = -1

        res = 0

        # check validity and calculate result
        for value in mpp.values():
            # if odd difference → impossible
            if value % 2 != 0:
                return -1

            # count extra elements
            res += max(0, value // 2)

        return res

nums1 = [3,4,3,4,4,4]
nums2 = [40,30,40,30,40,40]
# nums1 = [1,2,2]
# nums2 = [2,1,1]
# nums1 = [10,20]
# nums2 = [20,10]
obj = Solution()
print(obj.minCost(nums1, nums2))  



# | Aspect               | Value                                   |
# | -------------------- | --------------------------------------- |
# | **Problem Type**     | Greedy + Hashing (Frequency Balancing)  |
# | **Array Type**       | Unsorted Arrays                         |
# | **Algorithm**        | Frequency Count using Hash Map          |
# | **Approach**         | Count Difference → Validate → Compute   |
# | **Technique**        | Hash Map / Frequency Difference         |
# | **Time Complexity**  | O(n)                                    |
# | **Space Complexity** | O(n)                                    |