from collections import deque

class Solution:
    def weightedSum(self, parent: list[int], nums: list[int]) -> int:
        n = len(parent)

        # Build children list
        children = [[] for _ in range(n)]

        for i in range(1, n):
            children[parent[i]].append(i)

        # Find depth of every node
        depth = [0] * n
        depth[0] = 1

        q = deque([0])
        height = 1

        while q:
            node = q.popleft()

            for child in children[node]:
                depth[child] = depth[node] + 1
                height = max(height, depth[child])
                q.append(child)

        # Calculate weighted sum
        ans = 0

        for i in range(n):
            ans += nums[i] * (height - depth[i] + 1)

        return ans
    
parent = [-1,0,0,0,2,2]
nums = [5,2,3,1,4,6]
# parent = [-1,0,1,2]
# nums = [1,2,3,4]

print(Solution().weightedSum(parent, nums))


# | Aspect               | Value                                                         |
# | -------------------- | ------------------------------------------------------------- |
# | **Problem Type**     | **Tree**                                                      |
# | **Array Type**       | **Parent Array + Value Array**                                |
# | **Algorithm**        | **BFS (Breadth-First Search)**                                |
# | **Approach**         | **Build Tree → Find Depth & Height → Calculate Weighted Sum** |
# | **Technique**        | **Tree Traversal + Level/Depth Calculation**                  |
# | **Time Complexity**  | **O(n)**                                                      |
# | **Space Complexity** | **O(n)**                                                      |
