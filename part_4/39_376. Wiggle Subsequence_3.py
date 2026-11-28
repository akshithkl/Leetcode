class Solution:
    def wiggleMaxLength(self, nums):

        # Function to check wiggle recursively
        def solve(index, prevDiff):

            # At least current element itself
            ans = 1

            # Try all next elements
            for nextIndex in range(index + 1, len(nums)):

                # Current difference
                diff = nums[nextIndex] - nums[index]

                # Need alternating sign
                if (prevDiff <= 0 and diff > 0) or \
                   (prevDiff >= 0 and diff < 0):

                    # Take this element
                    ans = max(ans, 1 + solve(nextIndex, diff))

            return ans

        # Empty array
        if not nums:
            return 0

        result = 1

        # Start recursion from every index
        for i in range(len(nums)):
            result = max(result, solve(i, 0))

        return result
    

nums = [1,7,4,9,2,5]
s = Solution()
print(s.wiggleMaxLength(nums))  # Output: 6
    
# | Aspect               | Value                                |
# | -------------------- | ------------------------------------ |
# | **Problem Type**     | Recursion / Backtracking             |
# | **Array Type**       | Alternating Sequence                 |
# | **Algorithm**        | Brute Force                          |
# | **Approach**         | Generate all subsequences            |
# | **Technique**        | Recursive DFS                        |
# | **Time Complexity**  | O(2^n)                               |
# | **Space Complexity** | O(n)                                 |