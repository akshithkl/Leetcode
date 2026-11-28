class Solution:
    def minSwapsCouples(self, row) -> int:
        swaps = 0

        for i in range(0, len(row), 2):

            partner = row[i] ^ 1
            if row[i + 1] == partner:
                continue

            j = i + 2

            while row[j] != partner:
                j += 1

            row[i + 1], row[j] = row[j], row[i + 1]

            swaps += 1

        return swaps

row = [0,2,1,3]
print(Solution().minSwapsCouples(row))