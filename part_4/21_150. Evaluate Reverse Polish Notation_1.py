class Solution:
    def evalRPN(self, tokens) -> int:
        stack = []

        for v in tokens:
            if v in "+-/*":
                b = int(stack.pop())
                a = int(stack.pop())

                if v == "+":
                    ans = a + b
                elif v == "-":
                    ans = a - b
                elif v == "*":
                    ans = a * b
                else:
                    ans = int(a / b)
                
                stack.append(ans)
                
            else: 
                stack.append(int(v))


        return stack[0]         

tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
solution = Solution()
print(solution.evalRPN(tokens))


# | Aspect               | Value                             |
# | -------------------- | --------------------------------- |
# | **Problem Type**     | Expression Evaluation             |
# | **Array Type**       | Reverse Polish Notation (Postfix) |
# | **Algorithm**        | Stack                             |
# | **Approach**         | Iterate + Evaluate                |
# | **Technique**        | LIFO (Last In First Out)          |
# | **Time Complexity**  | **O(n)**                          |
# | **Space Complexity** | **O(n)**                          |
