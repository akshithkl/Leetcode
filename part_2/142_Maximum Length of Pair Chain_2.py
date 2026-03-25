class Solution:
    def findLongestChain(self, pairs):
        # Step 1: Sort pairs by first value
        pairs.sort(key=lambda x: x[0])
        n = len(pairs)

        memo = {}

        # Step 2: Recursive function
        def dfs(i, prev):
            # i = current index we are considering
            # prev = index of the last included pair, or -1 if none

            if i == n:
                return 0

            if (i, prev) in memo:
                return memo[(i, prev)]

            # Choice 1: Skip current pair
            take = 0
            not_take = dfs(i + 1, prev)

            # Choice 2: Take current pair if valid
            if prev == -1 or pairs[prev][1] < pairs[i][0]:
                take = 1 + dfs(i + 1, i)

            # Store result
            memo[(i, prev)] = max(take, not_take)
            return memo[(i, prev)]

        # Step 3: Start recursion
        return dfs(0, -1)

pairs = [[1,2],[2,3],[3,4]]
print(Solution().findLongestChain(pairs))  # Output: 2

# | **Aspect**             | **Details**                                                                       |
# | ---------------------- | --------------------------------------------------------------------------------- |
# | **Algorithm**          | Dynamic Programming with Memoization (Top-Down)                                   |
# | **Approach/Technique** | Recursive DFS with Memoization                                                    |
# | **Time Complexity**    | **O(n²)** where n is the number of pairs                                          |
# | **Space Complexity**   | **O(n²)** for memoization storage                                                 |
# | **Key Idea**           | Sort pairs by first element, then use recursion to explore including/excluding pairs |
