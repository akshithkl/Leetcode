class Solution:
    def findShortestSubArray(self, nums):
        n = len(nums)

        # Step 1: Find frequency of every number
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        # Step 2: Find degree
        degree = max(freq.values())

        answer = n

        # Step 3: For every number having degree,
        # find first and last occurrence
        for num in freq:
            if freq[num] == degree:

                first = -1
                last = -1

                for i in range(n):
                    if nums[i] == num:
                        if first == -1:
                            first = i
                        last = i

                # Step 4: Calculate subarray length
                length = last - first + 1

                answer = min(answer, length)

        return answer
    
nums = [1,2,2,3,1]
print(Solution().findShortestSubArray(nums))

# | Aspect               | Value                                                |
# | -------------------- | ---------------------------------------------------- |
# | **Problem Type**     | Array                                                |
# | **Array Type**       | Unsorted Array                                       |
# | **Algorithm**        | Brute Force                                          |
# | **Approach**         | Find degree → scan array for each number with degree |
# | **Technique**        | Frequency Counting + Linear Search                   |
# | **Time Complexity**  | **O(n²)** worst case                                 |
# | **Space Complexity** | **O(n)**                                             |
