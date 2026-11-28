class Solution:
    def minDistinctFreqPair(self, nums: list[int]) -> list[int]:
        table = {}
        for i in range(len(nums)):
            if nums[i] in table:
                table[nums[i]] += 1

            else:
                table[nums[i]] = 1

        sort_table = dict(sorted(table.items()))
        
        res = [-1, -1]
        visit = set()
        for k, v in sort_table.items():
            if v in visit:
                continue
            elif res[0] == -1:
                res[0] = k
                visit.add(v)

            elif res[0] < k:
                res[1] = k
                break

        
        if res[1] == -1:
            res[0] = -1
            return res
        else:
            return res

# nums = [1, 2, 2, 3, 3, 3]
nums = [1,1,2,2,3,4]
sol = Solution()
print(sol.minDistinctFreqPair(nums))  # Output: [1, 2]

# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Hash Map, Sorting                                |
# | **Technique**           | Frequency Counting, Sorting                      |
# | **Data Structure Used** | Hash Map, List                                   |
# | **Time Complexity**     |  O(n log n) due to sorting                       |
# | **Space Complexity**    |  O(n) for the hash map and sorted list            |
