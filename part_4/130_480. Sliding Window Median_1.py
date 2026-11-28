
import heapq
from collections import defaultdict

class Solution:
    def medianSlidingWindow(self, nums, k):
        small = []
        large = []
        delayed = defaultdict(int)

        small_size = 0
        large_size = 0
        result = []

        def prune(heap, is_small):
            while heap:
                num = -heap[0] if is_small else heap[0]

                if delayed[num] > 0:
                    delayed[num] -= 1
                    heapq.heappop(heap)
                else:
                    break

        def balance():
            nonlocal small_size, large_size

            if small_size > large_size + 1:
                num = -heapq.heappop(small)
                heapq.heappush(large, num)
                small_size -= 1
                large_size += 1
                prune(small, True)

            elif small_size < large_size:
                num = heapq.heappop(large)
                heapq.heappush(small, -num)
                large_size -= 1
                small_size += 1
                prune(large, False)

        def add_num(num):
            nonlocal small_size, large_size

            if not small or num <= -small[0]:
                heapq.heappush(small, -num)
                small_size += 1
            else:
                heapq.heappush(large, num)
                large_size += 1

            balance()

        def remove_num(num):
            nonlocal small_size, large_size

            delayed[num] += 1

            if num <= -small[0]:
                small_size -= 1
                if num == -small[0]:
                    prune(small, True)
            else:
                large_size -= 1
                if large and num == large[0]:
                    prune(large, False)

            balance()

        def get_median():
            if k % 2 == 1:
                return float(-small[0])
            return (-small[0] + large[0]) / 2.0

        for num in nums[:k]:
            add_num(num)

        result.append(get_median())

        for i in range(k, len(nums)):
            add_num(nums[i])
            remove_num(nums[i - k])
            result.append(get_median())

        return result


# Test the solution
if __name__ == "__main__":
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3

    sol = Solution()
    print(sol.medianSlidingWindow(nums, k))



# | Aspect               | Value                                      |
# |----------------------|--------------------------------------------|
# | Problem Type         | Sliding Window / Median                    |
# | Array Type           | Unsorted Array                             |
# | Algorithm            | Two Heaps                                  |
# | Approach             | Maintain Two Heaps for Efficient Median    |
# | Technique             | Heap + Lazy Deletion                       |
# | Time Complexity      | O(n log k) Amortized                       |
# | Space Complexity     | O(n) Worst Case with Lazy Deletion         |