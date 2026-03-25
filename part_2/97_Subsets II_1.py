class Solution:
    def subsetsWithDup(self, nums):
        res = []
        nums.sort()

        def backtrack(i, subset):
            if i == len(nums):
                res.append(subset[:])
                return
            
            subset.append(nums[i])
            backtrack(i + 1, subset)
            subset.pop()

            while i + 1 < len(nums) and nums[i] == nums[i+1]:
                i += 1
            
            backtrack(i + 1, subset)
        
        backtrack(0, [])
        return res

nums = [1, 2, 2, 2]
# nums = [1, 2, 3, 2]
# nums = [1,2,2]
print(Solution().subsetsWithDup(nums))


# | Aspect                  | Value                                        |
# | ----------------------- | -------------------------------------------- |
# | **Algorithm Technique** | Backtracking + Duplicate Skipping            |
# | **Time Complexity**     | O(2^n) (worst case, all subsets generated)   |
# | **Space Complexity**    | O(n) recursion stack + O(2^n) output storage |
