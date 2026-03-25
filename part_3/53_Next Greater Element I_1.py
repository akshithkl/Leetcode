class Solution:
    def nextGreaterElement(self, nums1, nums2):
        stack = []
        next_greater = {}

        for num in nums2:
            while stack and num > stack[-1]:
                prev = stack.pop()
                next_greater[prev] = num
            stack.append(num)

        while stack:
            next_greater[stack.pop()] = -1

        result = []
        for num in nums1:
            result.append(next_greater[num])

        return result

# Example Usage
nums1 = [4,1,2]
nums2 = [1,3,4,2]
print(Solution().nextGreaterElement(nums1, nums2))


# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Monotonic Stack                                                          |
# | **Approach**          | Next Greater Element Mapping                                             |
# | **Technique**         | Single Pass with Stack                                                   |
# Time: O(N + M)
# where N is the length of nums2 and M is the length of nums1.
# Space: O(N)
