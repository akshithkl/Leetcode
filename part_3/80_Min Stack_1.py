class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.minStack:
            self.minStack.append(val)
        else:
            self.minStack.append(min(val, self.minStack[-1]))

    def pop(self) -> None:
        if self.stack:
            self.stack.pop()
            self.minStack.pop()
        else:
            print("Stack is empty")

    def top(self) -> int:
        if self.stack:
            return self.stack[-1]
        return None

    def getMin(self) -> int:
        if self.minStack:
            return self.minStack[-1]
        return None


# --------- TEST / DRIVER CODE ---------
if __name__ == "__main__":
    ms = MinStack()

    ms.push(5)
    ms.push(3)
    ms.push(7)
    ms.push(2)

    print("Top:", ms.top())        # 2
    print("Min:", ms.getMin())     # 2

    ms.pop()

    print("Top after pop:", ms.top())    # 7
    print("Min after pop:", ms.getMin()) # 3
