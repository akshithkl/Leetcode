class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0
        
        for _ in range(32):
            result <<= 1        # shift result left
            result |= (n & 1)   # add last bit of n
            n >>= 1             # move to next bit
        
        return result

n = 43261596
sol = Solution()
print(sol.reverseBits(n))

# | Aspect               | Value                  |
# | -------------------- | ---------------------- |
# | **Problem Type**     | Bit Manipulation       |
# | **Technique**        | Bitwise Operations     |
# | **Algorithm**        | Iterative Bit Reversal |
# | **Time Complexity**  | O(1) (always 32 steps) |
# | **Space Complexity** | O(1)                   |
