class Solution:
    def combinationSum2(self, candidates, target):
        res = []
        path = []
        candidates.sort()

        def dfs(i):
            if sum(path) > target:
                return
            if sum(path) == target:
                res.append(path.copy())
                return
            
            for j in range(i, len(candidates)):
                if  i < j and candidates[j-1] == candidates[j]:
                    continue
                    
                path.append(candidates[j])
                dfs(j+1)

                path.pop()
             
        
        dfs(0)
        return res

candidates = [10,1,2,7,6,1,5]
target = 8
print(Solution().combinationSum2(candidates, target))
      
# | Category             | Value                              |
# | -------------------- | ---------------------------------- |
# | **Algorithm**        | Backtracking with pruning          |
# | **Technique**        | Sort + Skip Duplicates + Backtrack |
# | **Time Complexity**  | O(2ⁿ) worst-case, O(k × m) average |
# | **Space Complexity** | O(n) call stack, O(k × m) output   |
