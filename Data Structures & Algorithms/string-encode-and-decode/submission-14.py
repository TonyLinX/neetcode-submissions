class Solution:
    """
    * 核心: 給你一個字串陣列，丟到 encoder 輸出一個字串，再丟到 decoder 還原成 原本的字串陣列。 字串陣列最小可能是0個字串。字串也可能為空字串。
    * 想法:
        * 有解: 在 encoder 要把所有字串串再一起，變成一個大字串，首先要知道每一個字串得長度，然後這些字串是整個 ASCII 字母組成，所以包含所有
        英文數字符號。 5@HELLO5@WORLD4@cell。 複雜度: T:O(N), S:O(N)。
        * 無解: 不可能頂多就是空的
    """
    def encode(self, strs: List[str]) -> str:
        res = ""
        n = len(strs)

        for i in range(0, n):
            length = len(strs[i])
            res += str(length) + "@" + strs[i]
        return res
            
    def decode(self, s: str) -> List[str]:
        
        res = []
        n = len(s)
        i = 0

        while i < n:
            j = i
            length = 0
            while s[j] != "@":
                length = length*10 + int(s[j])
                j += 1
            res.append(s[j+1:j+1+length])
            i = j+1+length

        return res


            
