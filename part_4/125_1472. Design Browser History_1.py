class BrowserHistory:

    def __init__(self, homepage: str):
        self.history = [homepage]
        self.current = 0

    def visit(self, url: str) -> None:
        self.history = self.history[:self.current + 1]
        self.history.append(url)
        self.current += 1

    def back(self, steps: int) -> str:
        self.current = max(0, self.current - steps)
        return self.history[self.current]

    def forward(self, steps: int) -> str:
        self.current = min(len(self.history) - 1,
                           self.current + steps)
        return self.history[self.current]


# Input
operations = ["BrowserHistory","visit","visit","visit","back","back","forward","visit","forward","back","back"]

values = [["leetcode.com"],["google.com"],["facebook.com"],["youtube.com"],[1],[1],[1],["linkedin.com"],[2],[2],[7]]


# Run the operations
browser = None
output = []

for operation, value in zip(operations, values):

    if operation == "BrowserHistory":
        browser = BrowserHistory(value[0])
        output.append(None)

    elif operation == "visit":
        browser.visit(value[0])
        output.append(None)

    elif operation == "back":
        result = browser.back(value[0])
        output.append(result)

    elif operation == "forward":
        result = browser.forward(value[0])
        output.append(result)


print(output)



# | Aspect               | Value                                        |
# | -------------------- | -------------------------------------------- |
# | **Problem Type**     | Design / Data Structure                      |
# | **Array Type**       | Dynamic Array / List                         |
# | **Algorithm**        | Array Traversal using Index                  |
# | **Approach**         | Maintain history + current index             |
# | **Technique**        | Simulation + Array Slicing                   |
# | **Time Complexity**  | `visit`: O(n), `back`: O(1), `forward`: O(1) |
# | **Space Complexity** | O(n)                                         |
