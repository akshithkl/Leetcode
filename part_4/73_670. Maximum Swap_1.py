class Solution:
    def maximumSwap(self, num: int) -> int:
        digits = list(str(num))
        
        # last occurrence of each digit
        last = {int(d): i for i, d in enumerate(digits)}
        
        for i, d in enumerate(digits):
            curr = int(d)
            
            # look for a larger digit from 9 down to curr+1
            for bigger in range(9, curr, -1):
                if bigger in last and last[bigger] > i:
                    j = last[bigger]
                    digits[i], digits[j] = digits[j], digits[i]
                    return int("".join(digits))
        
        return num

num = 2736
solution = Solution()
print(solution.maximumSwap(num))  # Output: 7236


# | Aspect               | Value                                                                                                                                                                                                             |
# | -------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
# | **Problem Type**     | Greedy                                                                                                                                                                                                            |
# | **Array Type**       | Digits Array (String → Character Array)                                                                                                                                                                           |
# | **Algorithm**        | Greedy + Last Occurrence Mapping                                                                                                                                                                                  |
# | **Approach**         | Store the last occurrence of every digit (0–9). Traverse from left to right, and for each digit, check if a larger digit exists later. Swap once with the **rightmost occurrence** of the largest possible digit. |
# | **Technique**        | Greedy, Hash Map (Last Index), One-Pass Traversal                                                                                                                                                                 |
# | **Time Complexity**  | **O(n)** (10 comparisons per digit → O(10n) = O(n))                                                                                                                                                               |
# | **Space Complexity** | **O(1)** (Only 10 digits are stored in the map)                                                                                                                                                                   |
