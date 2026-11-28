
def canCross(stones):

    if stones[1] != 1:
        return False

    stone_set = set(stones)

    # dp[stone] = possible jump lengths
    dp = {stone: set() for stone in stones}

    # First jump is 1
    dp[0].add(0)

    for stone in stones:

        for jump in dp[stone]:

            # Next jump: k-1, k, k+1
            for next_jump in (jump - 1, jump, jump + 1):

                if next_jump <= 0:
                    continue

                next_stone = stone + next_jump

                if next_stone in stone_set:
                    dp[next_stone].add(next_jump)

    return len(dp[stones[-1]]) > 0


# Test Case
stones = [0, 1, 3, 5, 6, 8, 12, 17]

result = canCross(stones)

print(result)


# Aspect	Value
# Problem type	Dynamic Programming
# DP type	State DP
# Algorithm	Dynamic Programming + Hash Set
# Technique	Position + Previous Jump
# State	dp[position]
# Transition	k-1, k, k+1
# Time Complexity	O(n²)
# Space Complexity	O(n²)