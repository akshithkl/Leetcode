from collections import deque

class Solution:
    def maxSlidingWindow(self, nums, k: int):
        dq = deque()   # stores INDEXES
        res = []

        for i in range(len(nums)):

            # 1️⃣ Remove indexes out of window
            if dq and dq[0] == i - k:
                dq.popleft()

            # 2️⃣ Maintain decreasing order
            while dq and nums[dq[-1]] < nums[i]:
                dq.pop()

            # 3️⃣ Add current index
            dq.append(i)

            # 4️⃣ Window formed → record max
            if i >= k - 1:
                res.append(nums[dq[0]])

        return res


nums = [1,3,-1,-3,5,3,6,7]
k = 3
solution = Solution()
print(solution.maxSlidingWindow(nums, k))

# | Aspect               | Value                                      |
# | -------------------- | ------------------------------------------ |
# | **Problem Type**     | Sliding Window / Array Optimization        |
# | **Array Type**       | Unsorted Integer Array                     |
# | **Algorithm**        | Monotonic Queue (Deque)                    |
# | **Approach**         | Maintain decreasing deque of indexes       |
# | **Technique**        | Sliding Window + Monotonic Deque           |
# | **Time Complexity**  | O(n)                                       |
# | **Space Complexity** | O(k)                                       |