class Solution:
    def wiggleMaxLength(self, nums):

        n = len(nums)

        # Memoization dictionary
        dp = {}

        # index  -> current position
        # isUp   -> expecting increasing or decreasing
        def dfs(index, isUp):

            # If already computed
            if (index, isUp) in dp:
                return dp[(index, isUp)]

            # Minimum length is 1
            ans = 1

            # Try all next positions
            for j in range(index + 1, n):

                # Need increasing difference
                if isUp and nums[j] > nums[index]:
                    ans = max(ans, 1 + dfs(j, False))

                # Need decreasing difference
                elif not isUp and nums[j] < nums[index]:
                    ans = max(ans, 1 + dfs(j, True))

            # Store result
            dp[(index, isUp)] = ans

            return ans

        result = 1

        # Start from every index
        for i in range(n):

            # Start with increasing
            result = max(result, dfs(i, True))

            # Start with decreasing
            result = max(result, dfs(i, False))

        return result


nums = [1,7,4,9,2,5]
s = Solution()
print(s.wiggleMaxLength(nums))  # Output: 6

# | Aspect               | Value                                |
# | -------------------- | ------------------------------------ |
# | **Problem Type**     | Recursion with Memoization           |
# | **Array Type**       | Alternating Sequence                 |
# | **Algorithm**        | Top-Down Dynamic Programming         |
# | **Approach**         | Recursive DFS with Caching           |
# | **Technique**        | Memoization                          |
# | **Time Complexity**  | O(n^2)                               |
# | **Space Complexity** | O(n^2) (due to memoization)          |
