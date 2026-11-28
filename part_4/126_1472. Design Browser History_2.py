class BrowserHistory:

    def __init__(self, homepage: str):
        self.history = [homepage]
        self.current = 0

    def visit(self, url: str) -> None:
        # Remove all forward history
        self.history = self.history[:self.current + 1]

        # Add the new URL
        self.history.append(url)

        # Move current to the new URL
        self.current += 1

    def back(self, steps: int) -> str:
        # Move left, but don't go before the first page
        self.current = max(0, self.current - steps)
        return self.history[self.current]

    def forward(self, steps: int) -> str:
        # Move right, but don't go beyond the last page
        self.current = min(len(self.history) - 1,
                           self.current + steps)
        return self.history[self.current]


# -----------------------------
# Testing
# -----------------------------

browserHistory = BrowserHistory("leetcode.com")

browserHistory.visit("google.com")
browserHistory.visit("facebook.com")
browserHistory.visit("youtube.com")

print(browserHistory.back(1))       # facebook.com
print(browserHistory.back(1))       # google.com
print(browserHistory.forward(1))    # facebook.com

browserHistory.visit("linkedin.com")

print(browserHistory.forward(2))    # linkedin.com
print(browserHistory.back(2))       # google.com
print(browserHistory.back(7))       # leetcode.com



# | Aspect               | Value                                        |
# | -------------------- | -------------------------------------------- |
# | **Problem Type**     | Design / Data Structure                      |
# | **Array Type**       | Dynamic Array / List                         |
# | **Algorithm**        | Array Traversal using Index                  |
# | **Approach**         | Maintain history + current index             |
# | **Technique**        | Simulation + Array Slicing                   |
# | **Time Complexity**  | `visit`: O(n), `back`: O(1), `forward`: O(1) |
# | **Space Complexity** | O(n)                                         |
