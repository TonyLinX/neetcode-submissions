class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        * 題目: 給你一個字串，找到最長的子字串，且子字串是沒有重複的字元。
        * 想法: ，這個可以使用 two point，用一個 set 記錄目前字串有哪些字元，當沒有重複right 就一直延伸，
        當有重複透過 left，減少字元，嘗試把重複字元刪掉。
        可以使用 while，結束條件 right < n，沒重複就 right += 1，並計算長度以及更新最長的長度答案。如果重複，就 left += 1
        直到把重複字元刪掉。
        """

        n = len(s)
        left, right = 0, 0
        seen = set()
        res = 0
        while right < n:
            if s[right] not in seen:
                seen.add(s[right])
                res = max(res, right - left + 1)
                right += 1
            else:
                while s[right] in seen:
                    seen.remove(s[left])
                    left += 1        
            

        return res
        
            