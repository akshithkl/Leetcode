class Solution:
    def subsets(self, nums):
        res = [[]]  # start with the empty subset

        for num in nums:
            # for each existing subset, add num to make a new subset
            new_subsets = []
            for subset in res:
                new_subsets.append(subset + [num])
            res.extend(new_subsets)

        return res

# Example
nums = [1, 2, 3]
print(Solution().subsets(nums))



# | Aspect       | DFS (Top-Down)                       | DP Iterative (Bottom-Up)       |
# | ------------ | ------------------------------------ | ------------------------------ |
# | **Approach** | Recursive, explore include/exclude   | Iterative expansion of subsets |
# | **Time**     | `O(2^n * n)`                         | `O(2^n * n)`                   |
# | **Space**    | `O(2^n * n)` (output) + `O(n)` stack | `O(2^n * n)` (output)          |
# | **Style**    | Recursive (backtracking)             | Iterative (DP expansion)       |
