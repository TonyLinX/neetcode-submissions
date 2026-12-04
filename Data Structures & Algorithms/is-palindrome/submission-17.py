class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        * 題目: 給你一個字串，判斷是否是回文，字串是由ASCII 字元組成。長度至少是 1以上
        * 想法: 要忽略所有非數字以及字母的字元。 要判斷是否為回文，是從兩頭開始往中間比對，比到最後一個字元結束都沒有出現違反的情況
        回傳 true，如果中間出現不相等就回傳 false。 所以使用 left, right 從兩頭開始往內縮，直到 left > right時都沒有 false，代表
        就是回文。 每一次比對，必須忽略所有非數字以及字母的字元，所以左右邊都需要有 isalnum 來判斷是否是回文，如果不是就
        left ++, right --，並且要注意 left <= right。 如果不同就回傳 false，如果相同就 left ++, right -- 換下一個字母。
        複雜度: T:O(N), S:O(1)。
        """
        
        n = len(s)
        left, right = 0, n-1
        s = s.lower()
        while left <= right:
            while left <= right and not s[left].isalnum():
                left += 1
            while left <= right and not s[right].isalnum():
                right -= 1
                
            if left > right:
                break

            if s[left] != s[right]:
                return False
            else:
                left += 1
                right -= 1

        return True