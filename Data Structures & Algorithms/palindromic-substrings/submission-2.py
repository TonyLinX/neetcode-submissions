class Solution:
    def countSubstrings(self, s: str) -> int:
        """
        * 題目: 給你一個字串 s，由小寫字母組成。
        * 想法: 一樣分成奇數與偶數下去跑，使用two point 的方式去記錄所有的回文數量
        """

        res = 0
        n = len(s)

        # 奇數
        
        for i in range(0, n):
            left = right = i
            while left >= 0 and right < n and s[left] == s[right]:
                res += 1
                left -= 1
                right += 1
        # 偶數
        for i in range(0, n-1):
            left, right = i, i+1
            while left >= 0 and right < n and s[left] == s[right]:
                res += 1
                left -= 1
                right += 1

        return res