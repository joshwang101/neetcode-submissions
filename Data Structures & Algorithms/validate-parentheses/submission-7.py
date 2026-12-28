class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "]": "[", "}": "{"}
        stack = []

        for c in s:
            # if closed bracket
            if c in pairs:
                if not stack or stack.pop() != pairs[c]:
                    return False
            # if open bracket
            else:
                stack.append(c)
            
        return not stack
                