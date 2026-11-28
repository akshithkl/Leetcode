class Solution:
    def minOperations(self, nums):
        n = len(nums)
        
        ops1 = 0  # even index → prime
        ops2 = 0  # even index → non-prime
        
        for i in range(n):
            num = nums[i]
            
            # ---------- PRIME CHECK USING LOOP ----------
            isPrime = True
            if num < 2:
                isPrime = False
            elif num == 2:
                isPrime = True
            elif num % 2 == 0:
                isPrime = False
            else:
                j = 3
                while j * j <= num:
                    if num % j == 0:
                        isPrime = False
                        break
                    j += 2
            # -------------------------------------------
            
            # Pattern 1: even index → prime
            if i % 2 == 0:
                if not isPrime:
                    ops1 += 1
                if isPrime:
                    ops2 += 1
            else:
                if isPrime:
                    ops1 += 1
                if not isPrime:
                    ops2 += 1
        
        return min(ops1, ops2)

nums = [1,2,3,4]
sol = Solution()
print(sol.minOperations(nums))
  

# | Aspect               | Value                                  |
# | -------------------- | -------------------------------------- |
# | **Problem Type**     | Greedy + Math (Prime Checking)         |
# | **Array Type**       | Index-based Alternating Pattern        |
# | **Algorithm**        | Simulation (Check both patterns)       |
# | **Approach**         | Count mismatches for 2 possible cases  |
# | **Technique**        | Single pass + Inline Prime Checking    |
# | **Time Complexity**  | O(n √m) (m = max element in array)     |
# | **Space Complexity** | O(1)                                  |