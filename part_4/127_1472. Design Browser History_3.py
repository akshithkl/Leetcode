class BrowserHistory:

    def __init__(self, homepage):
        self.history = [homepage]
        self.current = 0

    def visit(self, url):
        self.history = self.history[:self.current + 1]
        self.history.append(url)
        self.current += 1

    def back(self, steps):
        for _ in range(steps):
            if self.current > 0:
                self.current -= 1

        return self.history[self.current]

    def forward(self, steps):
        for _ in range(steps):
            if self.current < len(self.history) - 1:
                self.current += 1

        return self.history[self.current]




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

# Bruteforce

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Design / Data Structure      |
# | **Array Type**       | Dynamic Array / List         |
# | **Algorithm**        | Index-based Simulation       |
# | **Approach**         | Directly update current index|
# | **Technique**        | Array Slicing + Index        |
# | **Time Complexity**  | O(n) visit, O(1) back/forward|
# | **Space Complexity** | O(n)                         |