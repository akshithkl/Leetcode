# Bruteforce
class Solution(object):
    def minimumTotal(self, triangle):
        if not triangle:
            return 0

        n = len(triangle)
        min_sum = float('inf')

        # Queue will store tuples of (row_index, col_index, current_sum)
        queue = []
        queue.append((0, 0, triangle[0][0]))

        while queue:
            i, j, path_sum = queue.pop()

            # If we're at the last row, update min_sum
            if i == n - 1:
                min_sum = min(min_sum, path_sum)
            else:
                # Move to next row: i+1, and columns j and j+1
                queue.append((i + 1, j, path_sum + triangle[i + 1][j]))
                queue.append((i + 1, j + 1, path_sum + triangle[i + 1][j + 1]))

        return min_sum

triangle = [[2],[3,4],[6,5,7],[4,1,8,3]]

sol = Solution()
result = sol.minimumTotal(triangle)
print(result)


# | Metric           | Value      |
# | ---------------- | ---------- |
# | Time Complexity  | **O(2^n)** |
# | Space Complexity | **O(2^n)** |


# ✅ Summary
# ✔ Brute-force without recursion.

# ✔ No dynamic programming.

# ❌ Not efficient — good only for understanding or very small inputs.