# Two pointer

class Solution(object):
    def maxArea(self, height):
        res = 0 
        L, R = 0, len(height) - 1

        while L < R:
            area = (R - L) * min(height[L], height[R])
            res = max(res, area)

            if height[L] < height[R]:
                L += 1
            else:
                R -= 1
        return res

a = Solution()
print(a.maxArea([1,8,6,2,5,4,8,3,7]))

# | Aspect               | Value                               |
# | -------------------- | ----------------------------------- |
# | **Problem Type**     | Two Pointer                         |
# | **Array Type**       | 1D Array (Heights)                    |
# | **Algorithm**        | Two Pointer Technique                 |
# | **Approach**         | Greedy + Iteration                   |
# | **Technique**        | Move the Pointer with Lesser Height   |
# | **Time Complexity**  | **O(n)**                             |
# | **Space Complexity** | **O(1)**                             |   

#  this is leetcode 11. Container With Most Water