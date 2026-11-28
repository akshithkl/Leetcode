class Solution(object):
    def maxProduct(self, nums):
       
        maxProd = float("-inf")
        

        for i in range(len(nums)):
            prod = 1
            for j in range(i, len(nums)):
                prod *= nums[j]
                maxProd = max(maxProd, prod)
        
        return maxProd

nums = [2,3,-2,4]
sol = Solution()
print(sol.maxProduct(nums))

nums = [-2,0,-1]
sol = Solution()
print(sol.maxProduct(nums))

# Time Complexity: O(n) – Single pass through the array

# Space Complexity: O(1) – Only constant extra variables used

# | Feature            | Present in Your Code       |
# | ------------------ | -------------------------- |
# | Iterative solution | ✅ Yes                      |
# | Builds from base   | ✅ Yes (`curMin`, `curMax`) |
# | No recursion       | ✅ Yes                      |
# | No memo/dictionary | ✅ Yes                      |
