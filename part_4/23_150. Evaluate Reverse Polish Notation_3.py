class Solution:
    def evalRPN(self, tokens) -> int:
        # tokens = tokens[:]  # copy

        while len(tokens) > 1:
            for i in range(len(tokens)):
                if tokens[i] in "+-/*":
                    a = int(tokens[i-2])
                    b = int(tokens[i-1])
                    op = tokens[i]

                    if op == "+":
                        val = a + b
                    elif op == "-":
                        val = a - b
                    elif op == "*":
                        val = a * b
                    else:
                        val = int(a / b)   # important

                    # replace a,b,op with result
                    tokens = tokens[:i-2] + [str(val)] + tokens[i+1:]
                    break   # restart scanning

        return int(tokens[0])
    
tokens = ["4","13","5","/","+"]
solution = Solution()
print(solution.evalRPN(tokens))


# Brute Force Approach: In-place Modification
# | Aspect               | Value                             |
# | -------------------- | --------------------------------- |
# | **Problem Type**     | Expression Evaluation             |
# | **Array Type**       | Reverse Polish Notation (Postfix) |
# | **Algorithm**        | Iteration                         |
# | **Approach**         | Iterate + Evaluate                |
# | **Technique**        | In-place Modification             |
# | **Time Complexity**  | **O(n^2)**                        |
# | **Space Complexity** | **O(n)**                          |