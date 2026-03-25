class Solution(object):
    def coinChangeGreedy(self, coins, amount):
        coins.sort(reverse=True)  # pick largest first
        count = 0
        
        for c in coins:
            if amount == 0:
                break
            use = amount // c   # maximum coins of this type
            count += use
            amount -= use * c
        
        return count if amount == 0 else -1


coins = [1, 2, 5]
amount = 11
sol = Solution()
print(sol.coinChangeGreedy(coins, amount))  # Output: 3 (5+5+1)


# | Aspect        | Value              |
# | ------------- | ------------------ |
# | **Technique** | Greedy             |
# | **Approach**  | Largest coin first |
# | **Time**      | O(len(coins))      |
# | **Space**     | O(1)               |
