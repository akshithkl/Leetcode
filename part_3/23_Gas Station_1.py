class Solution:
    def canCompleteCircuit(self, gas, cost):
        total_tank = 0      # total gas gained/lost overall
        current_tank = 0    # current gas while traveling
        start = 0           # candidate start index

        for i in range(len(gas)):
            diff = gas[i] - cost[i]
            total_tank += diff
            current_tank += diff

            # if we can't move from this point, reset start
            if current_tank < 0:
                start = i + 1
                current_tank = 0

        return start if total_tank >= 0 else -1


gas = [1,2,3,4,5]
cost = [3,4,5,1,2]
sol = Solution()
print(sol.canCompleteCircuit(gas, cost))  # Output: 3

# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Greedy Algorithm                                 |
# | **Technique**           | Single Pass with Tracking Variables              |
# | **Data Structure Used** | Simple Variables                                 |
# | **Goal**                | Find starting gas station index to complete circuit |
# | **Time Complexity**     | O(n)                                             |
# | **Space Complexity**    | O(1)                                             |
