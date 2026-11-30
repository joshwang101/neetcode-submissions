class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {')': '(', ']': '[', '}': '{'}

        for char in s:
            if char in pairs: # if closing
                if stack and stack[-1] == pairs[char]:
                    stack.pop()
                else:
                    return False
            else: # if opening
                stack.append(char)
        
        return not stack

