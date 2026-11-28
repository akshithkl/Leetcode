class Solution:
    def shipWithinDays(self, weights, days: int) -> int:
        left = max(weights)
        right = sum(weights)

        while left < right:
            mid = (left + right) // 2

            required_days = 1
            current_load = 0

            for w in weights:
                if current_load + w > mid:
                    required_days += 1
                    current_load = 0
                current_load += w

            if required_days <= days:
                right = mid      
            else:
                left = mid + 1   

        return left

weights = [1,2,3,4,5,6,7,8,9,10]
days = 5
s = Solution()
print(s.shipWithinDays(weights, days))

# Binary Search / Greedy
# | Complexity | Value                      |
# | ---------- | -------------------------- |
# | Time       | **O(n log(sum(weights)))** |
# | Space      | **O(1)**                   |
