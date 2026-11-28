class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []
        
        for digit in num:
            while stack and k > 0 and stack[-1] > digit:
                stack.pop()
                k -= 1
            stack.append(digit)
        
        # If k still remains, remove from end
        while k > 0:
            stack.pop()
            k -= 1
        
        # Build result
        result = ''.join(str(s) for s in stack )  # Remove leading zeros

        for c in result:
            if c != '0':
                break
            result = result[1:]
        
        return result if result else "0"
            
# num = "1432219"
# k = 3

num = "10200"
k = 1
s = Solution()
print(s.removeKdigits(num, k))


# | Aspect               | Value                                                      |
# | -------------------- | ---------------------------------------------------------- |
# | **Problem Type**     | Greedy Problem                                             |
# | **Array Type**       | Monotonic Stack                                            |
# | **Algorithm**        | Greedy + Stack                                             |
# | **Approach**         | Remove larger previous digits when a smaller digit appears |
# | **Technique**        | Monotonic Increasing Stack                                 |
# | **Time Complexity**  | O(n)                                                       |
# | **Space Complexity** | O(n)                                                       |
