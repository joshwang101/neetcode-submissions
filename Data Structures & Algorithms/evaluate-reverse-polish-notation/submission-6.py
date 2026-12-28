class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token == "+": 
                second, first = stack.pop(), stack.pop()
                stack.append(first + second)
            elif token == "-": 
                second, first = stack.pop(), stack.pop()
                stack.append(first - second)
            elif token == "*": 
                second, first = stack.pop(), stack.pop()
                stack.append(first * second)
            elif token == "/": 
                second, first = stack.pop(), stack.pop()
                stack.append(int(float(first) / float(second)))
            else:
                stack.append(int(token))

        return stack[-1]