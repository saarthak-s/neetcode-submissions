class Solution:
    def isValid(self, s: str) -> bool:
        pair = {')':'(',']':'[','}':'{'}
        stack = []
        for c in s:
            if c in pair.keys():
                if not stack or stack.pop() != pair[c]:
                    return False
            else:
                stack.append(c)

        return False if len(stack) !=0 else True