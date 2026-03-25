class Solution:
    def minimumK(self, nums):
        low, high = 1, 100000   # 10 ** 5
        ans = high

        while low <= high:
            mid = low + (high - low) // 2
            ops = self.solve(nums, mid)

            if ops <= mid * mid:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return low   

    def solve(self, nums, k):
        ops = 0
        for num in nums:
            ops += num // k
            if num % k != 0:
                ops += 1
        return ops

nums = [3,7,5]
print(Solution().minimumK(nums))
