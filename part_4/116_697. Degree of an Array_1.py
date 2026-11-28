class Solution:
    def findShortestSubArray(self, nums):
        freq = {}
        first = {}
        last = {}

        degree = 0

        for i, num in enumerate(nums):
            # frequency
            freq[num] = freq.get(num, 0) + 1

            # first occurrence
            if num not in first:
                first[num] = i

            # last occurrence
            last[num] = i

            # maximum frequency
            degree = max(degree, freq[num])

        answer = len(nums)

        for num in freq:
            if freq[num] == degree:
                length = last[num] - first[num] + 1
                answer = min(answer, length)

        return answer

nums = [1,2,2,3,1]
print(Solution().findShortestSubArray(nums))


# | Aspect               | Value                                             |
# | -------------------- | ------------------------------------------------- |
# | **Problem Type**     | Array / Hash Table                                |
# | **Array Type**       | Unsorted Array                                    |
# | **Algorithm**        | Hash Map                                          |
# | **Approach**         | Count frequency and track first & last occurrence |
# | **Technique**        | Frequency Counting + Index Tracking               |
# | **Time Complexity**  | **O(n)**                                          |
# | **Space Complexity** | **O(n)**                                          |
