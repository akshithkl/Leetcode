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
                if not prime(n):
                    while True:
                        n += 1
                        count += 1
                        if prime(n):
                            break

            else:
                if prime(n):
                    while True:
                        n += 1
                        count += 1
                        if not prime(n):
                            break

        return count

            
nums = [1,2,3,4]
sol = Solution()
print(sol.minOperations(nums))


# | Aspect               | Value                                |
# | -------------------- | ------------------------------------ |
# | **Problem Type**     | Array / Number Theory                |
# | **Array Type**       | 1D Integer Array                     |
# | **Algorithm**        | Iterative Traversal + Prime Checking |
# | **Approach**         | Greedy Simulation                    |
# | **Technique**        | Trial Division (Prime Check)         |
# | **Time Complexity**  | O(n * √m * k)                        |
# | **Space Complexity** | O(1)                                 |
