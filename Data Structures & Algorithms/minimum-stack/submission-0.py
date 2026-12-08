class MinStack:

    # initalize the stack
    def __init__(self):
        self.stack = []
        self.minstack = []

    # Push new element onto stack and keep track of minimum value
    def push(self, val: int) -> None:
        self.stack.append(val)
        val = min(val, self.minstack[-1] if self.minstack else val)
        self.minstack.append(val)

    # remove last element from stack
    def pop(self) -> None:
        self.stack.pop()
        self.minstack.pop()

    # retrieve top element
    def top(self) -> int:
        return self.stack[-1]
    # return the min value of current stack
    def getMin(self) -> int:
        return self.minstack[-1]
        
