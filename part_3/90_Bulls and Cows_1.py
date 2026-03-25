class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls = 0
        cows = 0
        
        count = [0] * 10
        
        for s, g in zip(secret, guess):
            if s == g:
                bulls += 1
            else:
                # If previously guess had this digit extra
                if count[int(s)] < 0:
                    cows += 1
                
                # If previously secret had this digit extra
                if count[int(g)] > 0:
                    cows += 1
                
                count[int(s)] += 1
                count[int(g)] -= 1
        
        return f"{bulls}A{cows}B"

secret = "1807"
guess = "7810"

sol = Solution()
print(sol.getHint(secret, guess))

# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Single Pass Counting                                                   |
# | **Approach**          | Count occurrences of each digit in secret and guess, then compute bulls and cows.
# | **Technique**         | Array for Counting Digits                                                  |
# | **Time Complexity**   | `O(n)` (where n is the length of the secret/guess)            |
# | **Space Complexity**  | `O(1)` (since the count array has a fixed size of 10 for digits 0-9)                                         |  