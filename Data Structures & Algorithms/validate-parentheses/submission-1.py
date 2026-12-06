class Solution:
    def peek(self, stack):
        return stack[-1] if stack else None
    def isValid(self, s: str) -> bool:
        stack = []
        for char in s:
            if ((char == '(') or (char == '{') or (char == '[')):
                stack.append(char)
            elif ((self.peek(stack) == '(' and char == ')') or (self.peek(stack) == '{' and char == '}') or (self.peek(stack) == '[' and char == ']')):
                stack.pop()
            else:
                return False
        
        return len(stack) == 0