class Solution:
    def evalRPN(self, tokens) -> int:
        stack = []

        for v in tokens:
            if v.lstrip('-').isdigit():
                stack.append(v)
            else:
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

        return stack[0]         

# tokens = ["2","1","+","3","*"]

tokens = ["-", "","10","6","9","3","+","-11","*","/","*","17","+","5","+"]
solution = Solution()
print(solution.evalRPN(tokens))