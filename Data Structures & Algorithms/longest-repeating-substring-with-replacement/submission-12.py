class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        * 題目: 給你一個字串s，字串都是大寫字母，以及一個 k，代表可以替換的次數，在替換次數內，回傳最長的相同字母的子字串長度。
        * 想法: 找到最長的子字串，可以用 two point, left 代表頭，right 代表尾，兩個都從 0 開始，只要目前的子字串長度減掉最多的字母數量小等於 k，
        right 就可繼續 +=1，反之，就要透過 left 來去掉頭部字串，然後重新計算最多的字母數量，然後確保子字串長度減掉最多的字母數量小等於 k，符合就
         right +=1，如果不符合就繼續  left += 1 去掉頭部字串。 結束條件就是 while right < n。 T:O(N), S:O(1)
        """
        
        n = len(s)
        count = [0]*26
        left, right = 0, 0
        res = 0
        
        while right < n:
            length = right - left + 1
            count[ord(s[right]) - ord("A")] += 1
            max_char = max(count)
            if length - max_char <= k:
                right += 1
                res = max(res, length)
            else:
                while length - max_char > k:
                    count[ord(s[left]) - ord("A")] -= 1
                    left += 1
                    length = right - left + 1
                    max_char = max(count)
                right += 1

        return res
                
        
        
        