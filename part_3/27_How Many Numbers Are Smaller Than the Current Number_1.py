class Solution:
    def smallerNumbersThanCurrent(self, nums):
        # Sort and keep original indices
        sorted_nums = sorted(nums)
        rank = {}  # number -> count of smaller numbers

        # Assign rank (smallest number gets 0)
        for i, num in enumerate(sorted_nums):
            if num not in rank:
                rank[num] = i

        # Build result using the map
        res = []
        for num in nums:
            res.append(rank[num])
        
        return res




# 🔍 Example Test
nums = [8, 1, 2, 2, 3]
sol = Solution()
print(sol.smallerNumbersThanCurrent(nums))  # ✅ Output: [4, 0, 1, 1, 3]

#  Sorting with Index Mapping
# | Complexity         | Value  | Reason                                         |
# | ------------------ | ------ | ---------------------------------------------- |
# | Time               | O(n log n) | Sorting the array                              |
# | Space              | O(n)   | Storing the sorted array and rank dictionary   |
# |Algorithm          | Sorting with Index Mapping                       |
# |Approach         | Sort and Map Smaller Counts                     |
# |Technique        | Sorting and Dictionary Mapping                   |
