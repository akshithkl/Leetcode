class Solution:
    def trap(self, height) -> int:

        n = len(height)
        water = 0

        for i in range(n):

            # Find maximum height on the left
            leftMax = 0
            for j in range(i + 1):
                leftMax = max(leftMax, height[j])

            # Find maximum height on the right
            rightMax = 0
            for j in range(i, n):
                rightMax = max(rightMax, height[j])

            # Water trapped at index i
            water += min(leftMax, rightMax) - height[i]

        return water

result = Solution()
print(result.trap([0,1,0,2,1,0,1,3,2,1,2,1]))


# | Aspect               | Value                             |
# | -------------------- | --------------------------------- |
# | **Problem Type**     | Array                             |
# | **Array Type**       | Elevation Map                     |
# | **Algorithm**        | Brute Force                       |
# | **Approach**         | Scan Left & Right for Every Index |
# | **Technique**        | Nested Loops                      |
# | **Time Complexity**  | **O(n²)**                         |
# | **Space Complexity** | **O(1)**                          |
