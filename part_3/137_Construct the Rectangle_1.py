class Solution:
    def constructRectangle(self, area: int):
        w = 1

        # find sqrt manually
        while w * w <= area:
            w += 1

        w -= 1   # step back to floor(sqrt(area))

        # find closest factor
        while area % w != 0:
            w -= 1

        L = area // w
        return [L, w]


area = 11
s = Solution()
print(s.constructRectangle(area))


# | Aspect               | Value                                      |
# | -------------------- | ------------------------------------------ |
# | **Problem Type**     | Math / Factorization Problem               |
# | **Array Type**       | Not Applicable (Number problem)            |
# | **Algorithm**        | Factor Search                              |
# | **Approach**         | Start from √area and search downward       |
# | **Technique**        | Greedy + Mathematical Optimization         |
# | **Time Complexity**  | O(√N)                                      |
# | **Space Complexity** | O(1)                                       |