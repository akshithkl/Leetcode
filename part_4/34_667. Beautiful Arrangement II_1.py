class Solution:
    def constructArray(self, n: int, k: int):
        ans = []

        left = 1
        right = k + 1

        while left <= right:

            ans.append(left)
            left += 1

            if left <= right:
                ans.append(right)
                right -= 1

        for num in range(k + 2, n + 1):
            ans.append(num)

        return ans

n = 4
k = 2

s = Solution()
print(s.constructArray(n, k))  # Output: [1, 4, 2, 3]

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | constructive                 |
# | **Array Type**       | integer                        |
# | **Algorithm**        | two-pointer                    |
# | **Approach**         | greedy                         |
# | **Technique**        | simulation                     |
# | **Time Complexity**  | O(n)                           |
# | **Space Complexity** | O(1)                           |
