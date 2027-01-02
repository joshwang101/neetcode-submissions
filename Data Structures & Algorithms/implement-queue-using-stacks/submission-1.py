class MyQueue:

    def __init__(self):
        self.back_stack = []
        self.front_stack = []

    def push(self, x: int) -> None:
        self.back_stack.append(x)

    def pop(self) -> int:
        if not self.front_stack:
            while self.back_stack:
                self.front_stack.append(self.back_stack.pop())
        return self.front_stack.pop()

    def peek(self) -> int:
        if not self.front_stack:
            while self.back_stack:
                self.front_stack.append(self.back_stack.pop())
        return self.front_stack[-1]

    def empty(self) -> bool:
        return not self.back_stack and not self.front_stack

       
   

# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()