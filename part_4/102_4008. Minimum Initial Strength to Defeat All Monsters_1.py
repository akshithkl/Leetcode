class Solution:
    def minimumInitialStrength(self, monsters, boosts):
        n = len(monsters)

        # Difference array to calculate bonus at each index
        diff = [0] * (n + 1)

        for l, r, v in boosts:
            diff[l] += v
            diff[r + 1] -= v

        # Calculate bonus for every monster
        bonus = [0] * n
        cur = 0

        for i in range(n):
            cur += diff[i]
            bonus[i] = cur

        # Check whether initial strength 'start' is enough
        def can_defeat(start):
            strength = start

            for i in range(n):
                if strength + bonus[i] < monsters[i]:
                    return False

                strength -= monsters[i]

                if strength < 0:
                    strength = 0

            return True

        # Maximum possible answer = sum(monsters)
        low = 0
        high = sum(monsters)

        while low < high:
            mid = (low + high) // 2

            if can_defeat(mid):
                high = mid
            else:
                low = mid + 1

        return low


monsters = [5,10,15]
boosts = [[1,1,10]]

print(Solution().minimumInitialStrength(monsters, boosts))


# | Aspect                | Technique                         |
# | --------------------- | --------------------------------- |
# | Boost calculation     | **Difference Array + Prefix Sum** |
# | Find minimum strength | **Binary Search on Answer**       |
# | Feasibility check     | **Greedy / Linear Simulation**    |
# | Time                  | **O(n + m + n log M)**            |
# | Space                 | **O(n)**                          |
