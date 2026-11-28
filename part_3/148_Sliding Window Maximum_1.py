from collections import deque
from typing import List

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        dq = deque()   # stores indices
        result = []

        for i in range(len(nums)):

            # remove indices outside window
            if dq and dq[0] <= i - k:
                dq.popleft()

            # maintain decreasing order
            while dq and nums[dq[-1]] < nums[i]:
                dq.pop()

            dq.append(i)

            # window formed
            if i >= k - 1:
                result.append(nums[dq[0]])

        return result

nums = [2, 7, 3, 1, 6, 2, 5, 8, 1, 4]
k = 4  
sol = Solution()
print(sol.maxSlidingWindow(nums, k))  # Output: [7, 7, 6, 6, 8, 8]


# | Aspect               | Value                     |
# | -------------------- | ------------------------- |
# | **Problem Type**     | Sliding Window            |
# | **Array Type**       | Fixed Size Window         |
# | **Algorithm**        | Monotonic Queue (Deque)   |
# | **Approach**         | Maintain decreasing deque |
# | **Technique**        | Sliding Window + Greedy   |
# | **Time Complexity**  | **O(n)**                  |
# | **Space Complexity** | **O(k)**                  |
