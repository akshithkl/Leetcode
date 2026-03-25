class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        n = len(secret)
        bulls = 0
        cows = 0
        
        used = [False] * n  # to mark used characters in secret
        
        # First pass: count bulls
        for i in range(n):
            if secret[i] == guess[i]:
                bulls += 1
                used[i] = True
        
        # Second pass: count cows
        for i in range(n):
            if secret[i] != guess[i]:  # skip bulls
                for j in range(n):
                    if not used[j] and guess[i] == secret[j] and i != j:
                        cows += 1
                        used[j] = True
                        break
        
        return f"{bulls}A{cows}B"


secret = "1807"
guess = "7810"

sol = Solution()
print(sol.getHint(secret, guess))

# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |  
# | **Algorithm**         | Two Pass Counting                                                   |
# | **Approach**          | First count bulls, then count cows while marking used characters.
# | **Technique**         | Boolean Array for Tracking Used Characters                                                  |
# | **Time Complexity**   | `O(n^2)` (due to the nested loop for counting cows)            |
# | **Space Complexity**  | `O(n)` (for the used array)                                         |