from collections import defaultdict

class Solution:
    def minScore(self, n: int, roads):
        
        graph = defaultdict(list)
        
        # build graph
        for a, b, d in roads:
            graph[a].append((b, d))
            graph[b].append((a, d))
        
        visited = set()
        ans = float('inf')
        
        def dfs(city, current_min):
            nonlocal ans
            
            # if reached city n
            if city == n:
                ans = min(ans, current_min)
                return
            
            visited.add(city)
            
            for nei, dist in graph[city]:
                if nei not in visited:
                    dfs(nei, min(current_min, dist))
            
            visited.remove(city)
        
        dfs(1, float('inf'))
        
        return ans
    

n = 4
roads = [[1,2,9],[2,3,6],[2,4,5],[1,4,7]]

obj = Solution()
print(obj.minScore(n, roads))

# Brute Force Python Code

# | Metric           | Value              |
# | ---------------- | ------------------ |
# | Time Complexity  | **O(2^n)**         |
# | Space Complexity | **O(n)**           |
# | Technique        | DFS + Backtracking |
