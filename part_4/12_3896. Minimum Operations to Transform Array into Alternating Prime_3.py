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

            if i % 2 == 0:
                # make it prime
                while not prime(n):
                    n += 1
                    count += 1
            else:
                # make it non-prime
                while prime(n):
                    n += 1
                    count += 1

        return count


nums = [1,2,3,4]
sol = Solution()
print(sol.minOperations(nums))


# | Aspect               | Value                                   |
# | -------------------- | --------------------------------------- |
# | **Problem Type**     | Greedy + Simulation                     |
# | **Array Type**       | Integer Array                           |
# | **Algorithm**        | Prime Checking (Trial Division)         |
# | **Approach**         | Increment element until condition met   |
# | **Technique**        | Brute Force + Conditional Iteration     |
# | **Time Complexity**  | O(n * k * √m)                           |
# | **Space Complexity** | O(1)                                    |