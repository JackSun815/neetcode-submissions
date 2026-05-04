class MinStack:

    def __init__(self):
        self.stack = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)

    def pop(self) -> None:
        if len(self.stack) > 0:
            self.stack.pop()

    def top(self) -> int:
        res = self.stack[-1]
        return res
        

    def getMin(self) -> int:
        minNum = min(self.stack)
        return minNum
        
