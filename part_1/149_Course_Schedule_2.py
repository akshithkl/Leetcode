class Solution:
    def canFinish(self, numCourses, prerequisites):

        # Step 1: Build graph manually (dictionary)
        graph = {}

        in_degree = [0] * numCourses

        for crs, pre in prerequisites:

            if pre not in graph:
                graph[pre] = []

            graph[pre].append(crs)
            in_degree[crs] += 1

        # Step 2: Manual queue (list)
        queue = []

        for i in range(numCourses):
            if in_degree[i] == 0:
                queue.append(i)

        visited = 0

        # Step 3: BFS
        while queue:

            course = queue.pop(0)   # simulate popleft()
            visited += 1

            if course in graph:

                for next_course in graph[course]:
                    in_degree[next_course] -= 1

                    if in_degree[next_course] == 0:
                        queue.append(next_course)

        # Step 4: Check if all courses processed
        return visited == numCourses


# -------- Example --------
numCourses = 5
prerequisites = [[0, 1],[0, 2],[1, 3],[1, 4],[3, 4]]
print(Solution().canFinish(numCourses, prerequisites))  # True

# Cycle example
# numCourses = 3
# prerequisites = [[0, 1],[1, 2],[2, 0]]
# print(Solution().canFinish(numCourses, prerequisites))  # False

# | Aspect               | Value                                     |
# | -------------------- | ----------------------------------------- |
# | **Problem Type**     | Graph (Directed, Cycle Detection)         |
# | **Array Type**       | 2D array/list for prerequisites           |
# | **Algorithm**        | BFS / Topological Sort (Kahn’s Algorithm) |
# | **Approach**         | BFS + in-degree array                     |
# | **Technique**        | Queue + Level processing                  |
# | **Time Complexity**  | O(V + E)                                  |
# | **Space Complexity** | O(V + E) for graph + O(V) for queue       |
