class Solution:
    def isValid(self, s: str) -> bool:
        stack = list()
        for i in s:
            match i:
                case "(":
                    stack = [")"] + stack
                    continue;
                case ")":
                    if (len(stack) <= 0) or (len(stack) > 0 and stack.pop(0) != ")"):
                        return False
                case "{":
                    stack = ["}"] + stack
                    continue;
                case "}":
                    if (len(stack) <= 0) or (len(stack) > 0 and stack.pop(0) != "}"):
                        return False
                case "[":
                    stack = ["]"] + stack
                    continue;
                case "]":
                    if (len(stack) <= 0) or (len(stack) > 0 and stack.pop(0) != "]"):
                        return False
        if len(stack) > 0:
            return False
        return True
                    