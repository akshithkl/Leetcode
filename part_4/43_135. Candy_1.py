class Solution:
    def candy(self, ratings):
        n = len(ratings)

        # Step 1: everyone gets 1 candy
        candies = [1] * n

        # Step 2: left -> right
        for i in range(1, n):
            if ratings[i] > ratings[i - 1]:
                candies[i] = candies[i - 1] + 1

        # Step 3: right -> left
        for i in range(n - 2, -1, -1):
            if ratings[i] > ratings[i + 1]:
                candies[i] = max(candies[i], candies[i + 1] + 1)

        return sum(candies)

ratings = [1,0,2]
solution = Solution()
print(solution.candy(ratings))

# | Aspect               | Value                                   |
# | -------------------- | --------------------------------------- |
# | **Problem Type**     | Greedy                                  |
# | **Array Type**       | Ratings Array                           |
# | **Algorithm**        | Two Pass Greedy                         |
# | **Approach**         | Left-to-Right + Right-to-Left Traversal |
# | **Technique**        | Local Optimal Choice                    |
# | **Time Complexity**  | `O(n)`                                  |
# | **Space Complexity** | `O(n)`                                  |
