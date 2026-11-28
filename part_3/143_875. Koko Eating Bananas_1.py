class Solution:
    def minEatingSpeed(self, piles, h: int) -> int:
        
        left = 1
        right = max(piles)

        while left < right:
            mid = (left + right) // 2
            # mid = left + (right - left) // 2

            hours = 0

            # calculate hours without math.ceil
            for pile in piles:
                hours += (pile + mid - 1) // mid

            if hours <= h:
                right = mid
            else:
                left = mid + 1

        return left

piles = [3,6,7,11]
h = 8
s = Solution()
print(s.minEatingSpeed(piles, h))


    
# | Aspect               | Value                                                   |
# | -------------------- | ------------------------------------------------------- |
# | **Problem Type**     | Binary Search on Answer                                 |
# | **Array Type**       | Unsorted input array (search space is sorted logically) |
# | **Algorithm**        | Binary Search                                           |
# | **Approach**         | Find minimum valid eating speed satisfying constraint   |
# | **Technique**        | Monotonic condition + Simulation check                  |
# | **Time Complexity**  | **O(n log M)** where `M = max(piles)`                   |
# | **Space Complexity** | **O(1)** (constant extra space)                         |

