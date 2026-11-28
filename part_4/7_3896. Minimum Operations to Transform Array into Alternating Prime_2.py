
class Solution:
    def minOperations(self, nums: list[int]) -> int:

        def prime(n):
            if n < 2:
                return False
            if n == 2:
                return True
            if n % 2 == 0:
                return False

            i = 3
            while i * i <= n:
                if n % i == 0:
                    return False
                i += 2
            return True

        count = 0

        for i in range(len(nums)):
            n = nums[i]

            # EVEN index → want PRIME
            if i % 2 == 0:
                while not prime(n):
                    n += 1
                    count += 1

            # ODD index → want NON-PRIME
            else:
                while prime(n):
                    n += 1
                    count += 1

        return count


# Test
nums = [1, 2, 3, 4]
sol = Solution()
print(sol.minOperations(nums))