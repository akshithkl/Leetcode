from collections import deque, defaultdict

class Solution:
    def canFinish(self, numCourses, prerequisites):
        # Step 1: Build adjacency list & in-degree count
        graph = defaultdict(list)
        in_degree = [0] * numCourses

        for crs, pre in prerequisites:
            graph[pre].append(crs)  # pre → crs
            in_degree[crs] += 1     # count prerequisites

        # Step 2: Add courses with 0 prerequisites to queue
        queue = deque([i for i in range(numCourses) if in_degree[i] == 0])

        visited = 0  # number of courses we can take

        # Step 3: BFS
        while queue:
            course = queue.popleft()
            visited += 1

            for next_course in graph[course]:
                in_degree[next_course] -= 1
                if in_degree[next_course] == 0:
                    queue.append(next_course)

        # Step 4: If visited all courses → no cycle
        return visited == numCourses


# -------- Example --------
numCourses = 5
prerequisites = [[0, 1],[0, 2],[1, 3],[1, 4],[3, 4]]
print(Solution().canFinish(numCourses, prerequisites))  # True

# Cycle example
numCourses = 3
prerequisites = [[0, 1],[1, 2],[2, 0]]
print(Solution().canFinish(numCourses, prerequisites))  # False

# | Aspect               | Value                                     |
# | -------------------- | ----------------------------------------- |
# | **Problem Type**     | Graph (Directed, Cycle Detection)         |
# | **Array Type**       | 2D array/list for prerequisites           |
# | **Algorithm**        | BFS / Topological Sort (Kahn’s Algorithm) |
# | **Approach**         | BFS + in-degree array                     |
# | **Technique**        | Queue + Level processing                  |
# | **Time Complexity**  | O(V + E)                                  |
# | **Space Complexity** | O(V + E) for graph + O(V) for queue       |
