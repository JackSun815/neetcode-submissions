class MinStack:

    def __init__(self):
        self.stack = []
        self.minstack = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minstack:
            # compare min if value is less than existing min, add val 
            if val <= self.minstack[-1]:
                self.minstack.append(val)
            else:
                self.minstack.append(self.minstack[-1])
        else:
            self.minstack.append(val)


    def pop(self) -> None:
        if len(self.stack) > 0:
            self.stack.pop()
            self.minstack.pop()

    def top(self) -> int:
        res = self.stack[-1]
        return res
        

    def getMin(self) -> int:
        return self.minstack[-1]
        
