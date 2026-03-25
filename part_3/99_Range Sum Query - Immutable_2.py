class NumArray:
    def __init__(self, nums):
        self.nums = nums
        n = len(nums)
        self.prefix = [0] * n
        
        # Build prefix sum without extra 0 at start
        if n > 0:
            self.prefix[0] = nums[0]
        for i in range(1, n):
            self.prefix[i] = self.prefix[i-1] + nums[i]

    def sumRange(self, left: int, right: int) -> int:
        if left == 0:
            return self.prefix[right]
        return self.prefix[right] - self.prefix[left - 1]

# Example usage
nums = [-2, 0, 3, -5, 2, -1]
obj = NumArray(nums)
print(obj.sumRange(0, 2))  # Output: 1  (-2 + 0 + 3)
print(obj.sumRange(2, 5))  # Output: -1 (3 -5 + 2 -1)



# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Range Sum Query              |
# | **Array Type**       | Integer Array                |
# | **Algorithm**        | Prefix Sum                   |
# | **Approach**         | Precomputation               |
# | **Technique**        | Storing prefix sums          |
# | **Time Complexity**   | O(1) for each query          |
# | **Space Complexity** | O(n)                    |

