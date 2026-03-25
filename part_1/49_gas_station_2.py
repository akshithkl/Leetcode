class Solution:
    def canCompleteCircuit(self, gas, cost) -> int:
        total_tank = 0     
        current_tank = 0   
        start = 0           

        for i in range(len(gas)):
            diff = gas[i] - cost[i]
            total_tank += diff
            current_tank += diff
  
            if current_tank < 0:
                start = i + 1
                current_tank = 0

        return start if total_tank >= 0 else -1
    
gas = [1,2,3,4,5]
cost = [3,4,5,1,2]


a = Solution()
print(a.canCompleteCircuit(gas, cost))

# | Part                    | Description                                                               |
# | ----------------------- | ------------------------------------------------------------------------- |
# | **Algorithm**           | Greedy Algorithm                                                           |
# | **Technique**           | Single Pass + Cumulative Sum                                                   |
# | **Data Structure Used** | Arrays for gas and cost, Integer variables for tracking total
# |                         | and index           |
# | **Goal**                | Determine the starting gas station index from which a complete circuit can
# |                         | be made, or return -1 if it's not possible. |
# | **Time Complexity**     | O(n)                                                                  |   
# | **Space Complexity**    | O(1)                                                                  |   