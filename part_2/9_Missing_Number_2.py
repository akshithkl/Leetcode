class Solution:
    def missingNumber(self, nums) -> int:
        n = len(nums)
        expected_sum = n * (n + 1) // 2
        actual_sum = sum(nums)
        return expected_sum - actual_sum
    
nums = [9,6,4,2,3,5,7,0,1]

print(Solution().missingNumber(nums))

# | **Aspect**           | **Details**                                                             |
# | -------------------- | ----------------------------------------------------------------------- |
# | **Time Complexity**  | `O(n)` — due to the `sum(nums)` operation                               |
# | **Space Complexity** | `O(1)` — only uses constant extra variables                             |
# | **Algorithm**        | Arithmetic Sum Formula                                                  |
# | **Approach**         | Compare the expected total (sum of 0 to n) with actual total            |
# | **Technique Used**   | Mathematical Trick (using `n(n+1)/2` formula)                           |
# | **Strength**         | Fast and space-efficient                                                |
# | **Limitation**       | Can overflow in languages without big integers (not an issue in Python) |
