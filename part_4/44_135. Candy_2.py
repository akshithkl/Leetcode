# Brute Force Approach

class Solution:
    def candy(self, ratings):
        n = len(ratings)

        # Initially give 1 candy to everyone
        candies = [1] * n

        changed = True

        # Keep updating until all conditions are satisfied
        while changed:
            changed = False

            for i in range(n):

                # Check left neighbor
                if i > 0 and ratings[i] > ratings[i - 1]:
                    if candies[i] <= candies[i - 1]:
                        candies[i] = candies[i - 1] + 1
                        changed = True

                # Check right neighbor
                if i < n - 1 and ratings[i] > ratings[i + 1]:
                    if candies[i] <= candies[i + 1]:
                        candies[i] = candies[i + 1] + 1
                        changed = True

        return sum(candies)


ratings = [1,0,2]

solution = Solution()
print(solution.candy(ratings))


# | Aspect               | Value                                   |
# | -------------------- | --------------------------------------- |
# | **Problem Type**     | Greedy                                  |
# | **Array Type**       | Ratings Array                           |
# | **Algorithm**        | Brute Force                             |
# | **Approach**         | Iterative Update                        |
# | **Technique**        | Local Optimal Choice                    |
# | **Time Complexity**  | `O(n^2)`                                |
# | **Space Complexity** | `O(n)`                                  |
