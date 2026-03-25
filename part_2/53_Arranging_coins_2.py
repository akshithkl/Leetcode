class Solution:
    def arrangeCoins(self, n):
        i = 1
        while n >= i:
            n -= i
            i += 1
        return i - 1  # Last complete row

n = 5
print(Solution().arrangeCoins(n))

# | Approach      | Time Complexity | Space Complexity |
# | ------------- | --------------- | ---------------- |
# | Brute Force   | O(n)            | O(1)             |

