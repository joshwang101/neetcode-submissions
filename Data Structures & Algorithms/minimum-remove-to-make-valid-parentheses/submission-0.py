class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        """
        When is it invalid:
        If the top of the stack does not contain a ( or is empty AND the letter is )
        
        """
        chars = list(s)
        stack = []

        # Remove invalid )
        for i, c in enumerate(chars):
            if c == '(':
                stack.append(i)
            elif c == ')':
                if stack:
                    stack.pop()
                else:
                    chars[i] = ''

        # Remove unmatched (
        for i in stack:
            chars[i] = ''

        return ''.join(chars)