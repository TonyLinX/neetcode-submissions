class Solution:
    def isValid(self, s: str) -> bool:
        """
        這個題目要回傳是否是 valid string
        valid 的判斷就是:
            * 左括號有一個對應相同類型的右括號
            * 左括號會按照正確的順序遇到又括號 -> ([)] 這樣就是有問題的
            * 右括號也會有一個相同類型的對應左括號
        * 當時的犯錯:
            * stack pop 前要判斷 stack 是否有東西
            * return True 之前要判斷 stack 是否都已清空
            * 不要在 if 裡面去放變數(pop)，然後在後面使用(pop)，會出問題:
                if len(stack) > 0:
                    pop = stack.pop()
                if c == ")" and pop != "(":
                    return False
                elif c == "}" and pop != "{":
                    return False
                elif c == "]" and pop != "[":
                    return False
        """
        
        stack = []

        for c in s:
            # 判斷是左括號還是右括號
            # 左括號放入 stack
            if c in ("(", "[", "{"):
                stack.append(c)
            else:
                # 右括號在 stack top 尋找對應的左括號
                # 先判斷 stack 為空，如果是空代表有多的右括號，回傳 false
                if len(stack) == 0:
                    return False
                # 判斷 stack top 是否是對應的左括號，不是救回傳false
                if (c == ")" and stack[-1] != "(" or 
                    c == "]" and stack[-1] != "[" or
                    c == "}" and stack[-1] != "{"
                ):
                    return False
                # 如果是 pop 掉， 繼續後面的字串
                stack.pop()
        
        # 所有字串都處裡玩，理論上 stack 為空，不為空代表還有其他左括號尚未解決
        if len(stack) != 0:
            return False

        return True
                

                    
        