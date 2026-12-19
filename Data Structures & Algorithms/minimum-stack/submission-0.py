class MinStack:
    def __init__(self):
        self.stack = []
        self.minElementList = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minElementList:
            self.minElementList.append(min(val, self.minElementList[-1]))
        else:
            self.minElementList.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.minElementList.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minElementList[-1]
            