
class Solution:
    def canFinish(self, numCourses, prerequisites):
        # Map each course to prereq list
        preMap = {i : [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        visitSet = set()
        def dfs(crs):
            if crs in visitSet:
                return False
            if preMap[crs] == []:
                return True

            visitSet.add(crs) 
            for pre in preMap[crs]:
                if not dfs(pre):
                    return False
            visitSet.remove(crs)
            preMap[crs] = []
            return True
            
        for crs in range(numCourses):
            if not dfs(crs): 
                return False
            
        return True

numCourses = 5
prerequisites = [[0, 1],[0, 2], [1, 3], [1, 4], [3, 4]]
print(Solution().canFinish(numCourses, prerequisites))

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Graph (Directed, Cycle Detection) |
# | **Array Type**       | 2D array/list for prerequisites |
# | **Algorithm**        | DFS with Cycle Detection      |
# | **Approach**         | DFS + Recursion              |
# | **Technique**        | Set for cycle detection       |
# | **Time Complexity**  | O(V + E)                     |
# | **Space Complexity** | O(V) (due to recursion stack and visit set) |