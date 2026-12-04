from collections import deque

class Solution:
    def isValid(self, s: str) -> bool:
        # If Open, push.
        # If closed, pop
        stack = deque([])
        valid_chars = set(["(", ")", "[", "]", "{", "}"])
        opened = set(["(", "[", "{"])
        closed = set([")", "]", "}"])
        for char in s:
            if char not in valid_chars:
                return False
            if char in opened:
                stack.append(char)
            if char in closed:
                if len(stack) > 0:
                    curr = stack.pop()
                else:
                    return False
                if char == ")" and curr != "(":
                    return False
                elif char == "]" and curr != "[":
                    return False
                elif char == "}" and curr != "{":
                    return False
        if len(stack) > 0:
            return False
        return True

