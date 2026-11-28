class Solution:
    def minimumInitialStrength(self, monsters, boosts):
        n = len(monsters)

        # Difference array
        diff = [0] * (n + 1)

        for l, r, v in boosts:
            diff[l] += v
            diff[r + 1] -= v

        ans = 0
        bonus = 0
        prefix = 0

        for i in range(n):
            bonus += diff[i]

            # If bonus alone cannot defeat this monster,
            # initial strength must cover the remaining requirement.
            if bonus < monsters[i]:
                required = prefix + monsters[i] - bonus
                ans = max(ans, required)

            prefix += monsters[i]

        return ans

monsters = [5,10,15]
boosts = [[1,1,10]]

print(Solution().minimumInitialStrength(monsters, boosts))

# | Aspect                           | Technique                         |
# | -------------------------------- | --------------------------------- |
# | **Boost calculation**            | **Difference Array + Prefix Sum** |
# | **Minimum strength calculation** | **Greedy**                        |
# | **Monster processing**           | **Linear Simulation**             |
# | **Time**                         | **O(n + m)**                      |
# | **Space**                        | **O(n)**                          |
