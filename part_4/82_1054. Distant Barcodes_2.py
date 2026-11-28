class Solution:
    def rearrangeBarcodes(self, barcodes):

        # Step 1: Count frequency manually
        freq = {}

        for x in barcodes:
            if x in freq:
                freq[x] += 1
            else:
                freq[x] = 1

        # Step 2: Convert dictionary to list manually
        arr = []

        for key in freq:
            arr.append([key, freq[key]])

        # Step 3: Sort manually (Selection Sort)
        n = len(arr)

        for i in range(n):
            maxIndex = i

            for j in range(i + 1, n):
                if arr[j][1] > arr[maxIndex][1]:
                    maxIndex = j

            arr[i], arr[maxIndex] = arr[maxIndex], arr[i]

        # arr example:
        # [[1,4], [2,2], [3,2]]

        # Step 4: Fill answer
        ans = [0] * len(barcodes)

        index = 0

        for pair in arr:

            num = pair[0]
            count = pair[1]

            while count > 0:

                ans[index] = num

                count -= 1
                index += 2

                if index >= len(barcodes):
                    index = 1

        return ans


barcodes = [1,1,1,1,2,2,3,3]

sol = Solution()
print(sol.rearrangeBarcodes(barcodes))



# | Aspect               | Value                                                                                       |
# | -------------------- | ------------------------------------------------------------------------------------------- |
# | **Problem Type**     | Greedy                                                                                      |
# | **Array Type**       | Frequency (Hash Map / Counter)                                                              |
# | **Algorithm**        | Greedy + Sorting (or Max Heap)                                                              |
# | **Approach**         | Count frequencies, place the most frequent barcode first in even indices (0,2,4...),
#  then fill odd indices (1,3,5...). |
# | **Technique**        | Frequency Counting + Greedy Placement                                                       |
# | **Time Complexity**  | **O(n log k)** (sorting `k` distinct elements) *(or O(n log k) with a heap)*                |
# | **Space Complexity** | **O(k)** for the frequency map *(plus O(n) for the output array)*                           |


