class Solution:
    def decodeString(self, s: str) -> str:
        count_stack = []
        string_stack = []
        current_string = ""
        current_num = 0

        for ch in s:
            if ch.isdigit():
                current_num = current_num * 10 + int(ch)
            elif ch == '[':
                count_stack.append(current_num)
                string_stack.append(current_string)
                current_string = ""
                current_num = 0
            elif ch == ']':
                repeat_times = count_stack.pop()
                previous_string = string_stack.pop()
                current_string = previous_string + current_string * repeat_times
            else:
                current_string += ch
        
        return current_string

s = "3[a]2[bc]"
# s = "2[a3[c2[x]]y]"
# s = "2[abc]3[cd]ef"
# s = "2[a3[c2[x]]y]"
sol = Solution()
print(sol.decodeString(s))  # Output: "aaabcbc"

# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Stack                                            |
# | **Technique**           | Iterative Parsing with Stacks                    |
# | **Data Structure Used** | Two Stacks (for counts and strings)              |
# | **Time Complexity**     |  O(n)                                             |
# | **Space Complexity**    |  O(m) where m is the maximum depth of nested brackets |
