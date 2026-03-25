class Solution:
    def arrayRankTransform(self, arr):
        Sort_arr = sorted(set(arr))
        RankTable = {}
        for i, val in enumerate(Sort_arr, start=1):
            RankTable[val] = i
        
        # Step 3: Replace each element with its rank
        for index, num in enumerate(arr):
            arr[index] = RankTable[num]
        
        return arr


arr = [37,12,28,9,100,56,80,5,12]
print(Solution().arrayRankTransform(arr))


# | **Aspect**             | **Details**                                                               |
# | ---------------------- | ------------------------------------------------------------------------- |
# | **Algorithm Approach** | Sorting + Hash Mapping                                                    |
# | **Technique**          | Coordinate Compression (map values to ranks)                              |
# | **Time Complexity**    | **O(n log n)** → sorting unique values dominates                          |
# | **Space Complexity**   | **O(n)** → dictionary for mapping + sorted list                           |
# | **Key Idea**           | Map each unique number to a rank (1-based index) and replace in the array |
