class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls = 0
        cows = 0
        count = {}
        
        for s, g in zip(secret, guess):
            if s == g:
                bulls += 1
            else:
                count[s] = count.get(s, 0) + 1
                if count.get(g, 0) > 0:
                    cows += 1
                    count[g] -= 1
                else:
                    count[g] = count.get(g, 0) - 1
        
        return f"{bulls}A{cows}B"


secret = "1807"
guess = "7810"

sol = Solution()
print(sol.getHint(secret, guess))

# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Single Pass Counting                                                   |
# | **Approach**          | Count occurrences of each digit in secret and guess, then compute bulls and cows.   
# | **Technique**         | Hash Map for Counting Digits                                                  |
# | **Time Complexity**   | `O(n)` (where n is the length of the secret/guess)            |
# | **Space Complexity**  | `O(1)` (since the count dictionary will have at most 10 keys for digits 0-9)                                         |
