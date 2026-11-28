class Solution:
    def trap(self, height) -> int:

        left = 0
        right = len(height) - 1

        leftMax = 0
        rightMax = 0

        water = 0

        while left < right:

            if height[left] < height[right]:

                if height[left] < leftMax:
                    water += leftMax - height[left]

                leftMax = max(leftMax, height[left])
                left += 1

            else:

                if height[right] < rightMax:
                    water += rightMax - height[right]

                rightMax = max(rightMax, height[right])
                right -= 1

        return water
    
result = Solution()
print(result.trap([0,1,0,2,1,0,1,3,2,1,2,1]))


# | Aspect               | Value                          |
# | -------------------- | ------------------------------ |
# | **Problem Type**     | Array, Two Pointers            |
# | **Array Type**       | Elevation Map (Height Array)   |
# | **Algorithm**        | Two Pointers                   |
# | **Approach**         | Greedy with LeftMax & RightMax |
# | **Technique**        | Opposite-End Two Pointers      |
# | **Time Complexity**  | **O(n)**                       |
# | **Space Complexity** | **O(1)**                       |
