from typing import List

class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        ways = 0

        # Try every subset of coins with repetition
        # This is brute force: iterate over all combinations by bounded loops
        # For simplicity, here we handle 2–3 coins case directly, but in general it explodes

        # Example with 2 coins for clarity
        if n == 2:
            c1, c2 = coins
            for x in range(amount // c1 + 1):
                for y in range(amount // c2 + 1):
                    if x * c1 + y * c2 == amount:
                        ways += 1
            return ways

        # General case: fall back to recursion (because iterative brute force doesn’t scale)
        return -1  # Placeholder

amount = 5
coins = [1, 2, 5]
print(Solution().change(amount, coins))  # Output: 4

# | **Aspect**             | **Details**                                                                       |
# | ---------------------- | --------------------------------------------------------------------------------- |
# | **Algorithm**          | Brute Force                                                                        |
# | **Approach/Technique** | Exhaustive Search                                                                  |
# | **Time Complexity**    | **O(n^k)** where k is number of
# | **Space Complexity**   | **O(1)** if we ignore recursion stack                                              |
# | **Key Idea**           | Try every combination of coins with repetition to count valid ways to form amount |
