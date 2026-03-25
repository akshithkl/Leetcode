class Solution:
    def maxSlidingWindow(self, nums, k: int):
        res = []
        window = []
        
        for i in range(len(nums)- k+1):
            window = nums[i:k+i]
            res.append(max(window))

        return res
nums = [1,3,-1,-3,5,3,6,7]
k = 3
solution = Solution()
print(solution.maxSlidingWindow(nums, k))


# | Aspect               | Value                                      |
# | -------------------- | ------------------------------------------ |
# | **Problem Type**      | Array / Sliding Window                     |
# | **Array Type**        | General                                    |
# | **Algorithm**         | Heap (max via negatives)                   |
# | **Approach**          | Maintain window via priority queue          |
# | **Technique**         | Lazy deletion of outdated entries          |
# | **Time Complexity**   | O(n log n)                                 |
# | **Space Complexity**  | O(k)                                       |