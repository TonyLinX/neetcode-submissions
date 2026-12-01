class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        * 題目: 給你一個字串檢查她是不是回文， return true or false。
        * 想法: 最短長度 1， 只能要能比較所以字母沒有中途 faslse  就回傳 true。 比對過程就是用 two pint 從尾巴與頭一路往中間
        比對是否相同，但是要忽略所有非數字母的char，比對完這個字母就 left += 1, right -= 1 找下一個字母。 
        這樣複雜度就是 T:O(N),S:O(1)
        """
        n = len(s)

        left, right = 0, n-1
        s = s.lower()

        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1

            if left >= right:
                break

            if s[left] != s[right]:
                return False

            left = left + 1
            right = right - 1
            
        return True