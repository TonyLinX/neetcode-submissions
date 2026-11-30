class Solution:
    def isValid(self, s: str) -> bool:
        """
        * 題目: 給你一個字串，都是由括號組成。 然後判斷這字串是不是合法的括號。
            1. 開的括號配上同樣型式的關的括號
            2. 開的括號要在正確的順序 ()，不是 )(
            3. 每一個關的括號會對應到一個開的括號。 所以不會有單獨的 ( or )
        * 想法: 當我們遇到左括號，我們不知道後面還有沒有其他的左括號，所以可以先放在 list 裡面，但當我們遇到右括號的時候，就需要
        從之前儲存的左括號中找到對應的括號。 所以我們必須從 list 裡面拿出相同 type 的左括號，理論上合法的括號順序， stack 的 top
        就應該是對應的左括號，如果不是救回傳 false，如果最後 stack 不為空 or 多一個右括號都是 fasle。 複雜度: T:O(N) 就是左到右
        遍歷， stack 操作也都是 O(1)，S:O(N)。
        """

        stack = []

        for c in s:
            if c in ("(", "{", "["):
                stack.append(c)
            else:
                if len(stack) != 0 and c == ")" and stack[-1] == "(":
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