class Solution:
    def isValid(self, s: str) -> bool:
        map = {'(': ')', '{': '}', '[': ']'}

        stack = []
        for x in s:
            if x in map:
                stack.append(x)
            elif len(stack) == 0 or x != map[stack.pop()]:
                return False
        return len(stack) == 0