class Solution:
    def maximum69Number (self, num: int) -> int:
        s = list(str(num))
        for i in range(len(s)):
            if s[i] == '6':
                s[i] = '9'
                break
        return int(''.join(s))

num = 9669
a = Solution()
print(a.maximum69Number(num))

# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Greedy Algorithm                                                         |
# | **Approach**          | Single Pass String Manipulation                                         |
# | **Technique**         | Character Replacement                                                   |
# | **Time Complexity**   | `O(d)` (where d is the number of digits in the input number)             |
# | **Space Complexity**  | `O(d)` (for the string representation of the number)                      |
