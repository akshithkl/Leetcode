class NumArray:

    def __init__(self, nums):
        self.prefix = [0] * (len(nums) + 1)

        for i in range(len(nums)):
            self.prefix[i+1] =  self.prefix[i] + nums[i]
        

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right+1] - self.prefix[left]

# nums = [-2, 0, 3, -5, 2, -1]
nums = [1,2,3,4,5]
obj = NumArray(nums)
print(obj.sumRange(0, 2))  # Output: 1
print(obj.sumRange(2, 5))  # Output: -1


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Range Sum Query              |
# | **Array Type**       | Integer Array                |
# | **Algorithm**        | Prefix Sum                   |
# | **Approach**         | Precomputation               |
# | **Technique**        | Storing prefix sums          |
# | **Time Complexity**   | O(1) for each query          |
# | **Space Complexity** | O(n)                    |

