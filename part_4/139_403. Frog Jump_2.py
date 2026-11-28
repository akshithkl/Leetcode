
def canCross(stones):

    if stones[1] != 1:
        return False

    stone_set = set(stones)
    target = stones[-1]

    memo = {}

    def dfs(position, last_jump):

        # Base case
        if position == target:
            return True

        # Check memo
        state = (position, last_jump)

        if state in memo:
            return memo[state]

        # Try k-1, k, k+1
        for next_jump in (last_jump - 1, last_jump, last_jump + 1):

            if next_jump <= 0:
                continue

            next_position = position + next_jump

            if next_position in stone_set:

                if dfs(next_position, next_jump):
                    memo[state] = True
                    return True

        memo[state] = False
        return False

    # First jump is 1
    return dfs(1, 1)


# Test Case
stones = [0, 1, 3, 5, 6, 8, 12, 17]

print(canCross(stones))



# Aspect	Value
# DP Type	Top-Down DP
# Technique	Recursion + Memoization
# State	(position, last_jump)
# Transition	k-1, k, k+1
# Time Complexity	O(n²)
# Space Complexity	O(n²)