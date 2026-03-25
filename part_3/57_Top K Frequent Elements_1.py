class Solution:
    def topKFrequent(self, nums, k: int):
        freq = {}
        for n in nums:
            if n not in freq:
                freq[n] = 1
            else:
                freq[n] += 1

        buckets = [[] for _ in range(len(nums) + 1)]

        for num in freq:
            count = freq[num]
            buckets[count].append(num)

        result = []
        for count in range(len(buckets) - 1, -1, -1):
            for num in buckets[count]:
                result.append(num)
                if len(result) == k:
                    return result

nums = [1,1,1,2,2,3,3,4]
k = 2
print(Solution().topKFrequent(nums, k))


# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Bucket Sort                                                              |
# | **Approach**          | Frequency Counting with Buckets                                          |
# | **Technique**         | Counting Frequencies and Collecting Top K                                |
# Time: O(N)
# where N is the length of nums.
# Space: O(N)
