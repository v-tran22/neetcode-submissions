class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {"(":")","{":"}","[":"]"}
        stack = []
        for x in s:
            if x in pairs:
                stack.append(x)
            elif len(stack) == 0 or x != pairs[stack.pop()]:
                return False
        return len(stack) == 0
        