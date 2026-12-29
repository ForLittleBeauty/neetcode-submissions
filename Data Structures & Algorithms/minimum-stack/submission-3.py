class MinStack:

    def __init__(self):
        self.minValueStack = []
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if  not self.minValueStack or (self.minValueStack and val<= self.minValueStack[-1]):
            self.minValueStack.append(val)
        

    def pop(self) -> None:
        val = self.stack.pop()
        if val == self.minValueStack[-1]:
            self.minValueStack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minValueStack[-1]
