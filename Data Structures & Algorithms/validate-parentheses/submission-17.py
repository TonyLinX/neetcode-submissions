class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []
        n = len(s)

        for i in range(n):
            if s[i] in ["[", "{", "("]:
                stack.append(s[i])
                continue

            if (len(stack) == 0 or 
                s[i] == "]" and stack[-1] != "[" or 
                s[i] == ")" and stack[-1] != "(" or 
                s[i] == "}" and stack[-1] != "{" ):
                    return False

            stack.pop()

        if len(stack) != 0:
            return False

        return True


        