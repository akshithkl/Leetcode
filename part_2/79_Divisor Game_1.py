class Solution:
    def divisorGame(self, n: int) -> bool:
        memo = [-1] * (n + 1)  # -1 means "not computed yet"
        
        def canWin(num):
            # Base case
            if num == 1:
                return False
            
            # If already computed, return from memo
            if memo[num] != -1:
                return memo[num]
            
            # Try all divisors
            for x in range(1, num):
                if num % x == 0:
                    if not canWin(num - x):  # opponent loses → you win
                        memo[num] = True
                        return True
            
            memo[num] = False
            return False
        
        return canWin(n)
n = 8
print(Solution().divisorGame(n))

# | Aspect              | Value                     |
# | ------------------- | ------------------------- |
# | Algorithm technique | Top-down DP (Memoization) |
# | Time Complexity     | O(n²) in worst case       |
# | Space Complexity    | O(n)                      |