from typing import List
class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        total = sum(matchsticks)
        if total % 4 != 0:
            return False

        target = total // 4

        # Try every possible way to assign each matchstick to one of the 4 sides
        def backtrack(index, sides):
            if index == len(matchsticks):
                return sides[0] == sides[1] == sides[2] == sides[3] == target
            
            for i in range(4):
                sides[i] += matchsticks[index]
                if backtrack(index + 1, sides):
                    return True
                sides[i] -= matchsticks[index]
            return False

        return backtrack(0, [0, 0, 0, 0])

matchsticks = [1,1,2,2,2]
print(Solution().makesquare(matchsticks))

# Bruteforce

# Time & Space Complexity (Brute Force)
# Time complexity: O(4^n) – each stick can go to 4 sides.

# Space complexity: O(n) – recursion stack depth.

