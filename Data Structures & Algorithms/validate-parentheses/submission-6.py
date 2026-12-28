class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "]": "[", "}": "{"}
        stack = []

        for c in s:
            # if closed bracket
            if c in pairs:
                if stack and stack[-1] == pairs[c]:
                    stack.pop()
                else:
                    return False

            # if open bracket
            else:
                stack.append(c)
        
        if stack:
            return False
        return True
                