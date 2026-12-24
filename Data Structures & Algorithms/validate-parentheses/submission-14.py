class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque([])
        opn = "({["
        cls = ")}]"
        for i in range(len(s)):
            if s[i] == "(":
                stack.append(")")
            elif s[i] == "{":
                stack.append("}")
            elif s[i] == "[":
                stack.append("]")
            elif s[i] in cls:
                if len(stack) > 0:
                    curr = stack.pop()
                else:
                    return False
                if curr != s[i]:
                    return False
        if len(stack) > 0:
            return False
        return True