class Solution:
    def isValid(self, s: str) -> bool:
        """
        * 題目: 給你一個字串，這個字串由括號組成，判斷是否是正確順序的括號
        * 想法: 正確順序的括號有幾個條件:
                1. 每一個左括號對應的都是相同樣式的右括號
                2. 每一個左括號與右括號都有配對不能單獨
                3. 每一個左括號遇到對應的右括號，順序一定是在右括號前面
            所以想法是遇到左括號，不知道還有沒有其他左括號，所以可以先暫時儲存起來，遇到右括號，就要先處裡，他要找到對應的左括號，
            那拆解這個右括號，一定是找前面出現過且最近的左括號作為對應，所以可以發現越晚放進去的左括號反而是先被拿出來，這種Last in
            first out 的操作，就可以用 stack。 複雜度: T:O(N)， S:O(N)
        """

        n = len(s)
        stack = []
        for c in s:
            if c in ("(", "{", "["):
                stack.append(c)
            elif len(stack) != 0 and c == ")" and stack[-1] == "(":
                stack.pop()
            elif len(stack) != 0 and c == "}" and stack[-1] == "{":
                stack.pop()
            elif len(stack) != 0 and c == "]" and stack[-1] == "[":

                stack.pop()

            else:
                return False

        

        if len(stack) != 0:
            return False

        return True
