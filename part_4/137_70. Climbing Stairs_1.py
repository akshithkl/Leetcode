
def climb_stairs(n):
    if n <= 2:
        return n

    prev2 = 1  # ways to reach step 1
    prev1 = 2  # ways to reach step 2

    for i in range(3, n + 1):
        current = prev1 + prev2

        prev2 = prev1
        prev1 = current

    return prev1


# Test in VS Code
n = 5
print(climb_stairs(n))  # Output: 8


# Aspect	Value
# Problem Type	Dynamic Programming
# Algorithm	Fibonacci / DP
# Approach	Bottom-Up
# Technique	Space Optimization
# Time Complexity	O(n)
# Space Complexity	O(1)