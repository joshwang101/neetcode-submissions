class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        stack = []
        chars = list(s)

        for i, c in enumerate(s):
            # if you find a closing bracket with no opening, remove it
            # if you have a leftover opening bracket after going through the array, remove it
            if c == "(":
                stack.append(i)
            elif c == ")":
                if stack:
                    stack.pop()
                else:
                    chars[i] = ""

        for i in stack:
            chars[i] = ""

        return "".join(chars)
