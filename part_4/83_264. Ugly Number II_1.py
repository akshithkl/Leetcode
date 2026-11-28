class Solution:
    def nthUglyNumber(self, n: int) -> int:
        ugly = [1] * n

        i2 = i3 = i5 = 0

        for i in range(1, n):
            next2 = ugly[i2] * 2
            next3 = ugly[i3] * 3
            next5 = ugly[i5] * 5

            ugly[i] = min(next2, next3, next5)

            if ugly[i] == next2:
                i2 += 1

            if ugly[i] == next3:
                i3 += 1

            if ugly[i] == next5:
                i5 += 1

        return ugly[-1]

sol = Solution()
n = 10
result = sol.nthUglyNumber(n)
print(result)

# | Aspect               | Value                                                                    |
# | -------------------- | ------------------------------------------------------------------------ |
# | **Problem Type**     | Dynamic Programming                                                      |
# | **Array Type**       | 1D DP Array                                                              |
# | **Algorithm**        | Three Pointers (DP)                                                      |
# | **Approach**         | Generate ugly numbers in increasing order using multiples of 2, 3, and 5 |
# | **Technique**        | Dynamic Programming + Multiple Pointers                                  |
# | **Time Complexity**  | **O(n)**                                                                 |
# | **Space Complexity** | **O(n)**                                                                 |

