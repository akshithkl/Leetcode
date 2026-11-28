# Back_Tracking
class Solution(object):
    def combinationSum(self, candidates, target):
        res = []
        cur = []

        def dfs(i,total):
            if total == target:
                # res.append(list(cur))
                res.append(cur[:])
                return

            if i >= len(candidates) or total > target:
                return

            cur.append(candidates[i])
            dfs(i, total + candidates[i])
            
            cur.pop()
            dfs(i+1, total)
           
        dfs(0,0)
        return res
candidates = [2,3,6,7]
target = 7

sol = Solution()
print(sol.combinationSum(candidates, target))

# Algorithm approach / technique:
# DFS (Depth-First Search) with Backtracking.

# Time Complexity

# Worst case: O(N ^ (T / M))
# where
# N = number of candidates
# T = target value
# M = minimum value in candidates
# O(output size).
  
# Space Complexity

# O(T / M) for recursion stack

# Plus O(output size) to store all valid combinations