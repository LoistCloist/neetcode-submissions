from collections import deque
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = deque([])
        sum = 0
        for tkn in tokens:
            match tkn:
                case "+":
                    temp = stack.pop() + stack.pop()
                    stack.append(temp)
                case "-":
                    b = stack.pop()
                    a = stack.pop()
                    temp = a - b
                    stack.append(temp)
                case "*":
                    temp = stack.pop() * stack.pop()
                    stack.append(temp)
                case "/":
                    b = stack.pop()
                    a = stack.pop()
                    temp = int(a/b)
                    stack.append(temp)
                case _:
                    stack.append(int(tkn))
        return int(stack.pop())