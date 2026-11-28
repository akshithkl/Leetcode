class Solution:
    def trap(self, height):
        n = len(height)

        ans = 0
        left_max = [0] * n
        right_max = [0] * n

        left_max[0] = height[0]
        for i in range(1,n):
            left_max[i] = max(left_max[i-1],height[i])
        
        right_max[-1] = height[-1]
        for i in range(n-2,-1,-1):
            right_max[i] = max(right_max[i+1],height[i])

        for i in range(n):
            ans += min(left_max[i],right_max[i])-height[i]
        return ans




result = Solution()
print(result.trap([0,1,0,2,1,0,1,3,2,1,2,1]))

# | Aspect               | Value                               |
# | -------------------- | ----------------------------------- |
# | **Problem Type**     | Two Pointer / Dynamic Programming    |
# | **Array Type**       | 1D Array (Heights)                    |
# | **Algorithm**        | Precompute Left and Right Max Arrays  |
# | **Approach**         | Dynamic Programming + Iteration       |
# | **Technique**        | Preprocessing + Single Pass Calculation |
# | **Time Complexity**  | **O(n)**                             |   
# | **Space Complexity** | **O(n)** (due to left_max and right_max arrays) |
