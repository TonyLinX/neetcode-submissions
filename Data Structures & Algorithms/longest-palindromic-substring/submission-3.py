class Solution:
    def longestPalindrome(self, s: str) -> str:
        """
        * 題目: 給你一 string ，這個 string長度至少為1，只由 數字跟英文字母組成，要你回傳
        最長的回文。
        * 想法: 看了 constraints 發現長度是 1- 1000，  代表 O(N^2) 可以被接受。 那回文有兩種，一種
        是偶數回文一種是奇數回文，這兩個分開坐，最後比較誰有最長的作為答案。先以奇數來說，
        可以從字串的每一個c開始作為中間點，去看她左右回文最常到多少，記錄起來。 那偶數來說就是用兩個點
        作為中間點，一樣去找最長的回文，記錄起來。接下奇數跟偶數答案做比較，回傳最長得
        
        """
        length = float("-INF")
        start, end = float('INF'), float("INF")
        n = len(s)

        # 奇數
        for i in range(0, n):
            left = right = i
            while left >= 0 and right < n and s[left] == s[right]:
                temp = right - left + 1
                if length < temp:
                    start, end = left, right+1
                    length = temp
                left -= 1
                right += 1

        # 偶數
        for i in range(0, n-1):
            left, right = i, i+1
            while left >= 0 and right < n and s[left] == s[right]:
                temp = right - left + 1
                if length < temp:
                    start, end = left, right+1
                    length = temp
                left -= 1
                right += 1

        return s[start:end]