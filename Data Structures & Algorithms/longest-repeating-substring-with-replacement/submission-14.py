class Solution:
    def characterReplacement(self, s: str, k: int) -> int: 
        """
        * 題目: 給你一個字串，這個字串是由大寫字母組成，回傳最長的相同字母的字串的長度。
        * 想法: 要找到這種字串，可以用 sliding window，使用 left, right 去維護 window 的長度。
        合法的 window 就是目前 window 的長度去減掉最多字母的數量 <= k，可以用 count list 去記錄目前 window 所有字母的數量。
        left, right 由 0,0開始，計算 count，判斷目前這樣 window 是否合法，合法季計算長度，更新答案，然後 right += 1 擴展 window 長度。繼續
        判斷目前新的 window 是否合法直到 while right < n。 如果不合法將 window  的左邊縮減，更新 count , length， 然後判斷目前更新後的
        window是否合法，更新後就繼續right += 1， 拓展成新的 window。 T:O(N), S:O(1)
        """

        n = len(s)
        left, right = 0, 0
        count = [0] * 26
        res = 0
        while right < n:
            count[ord(s[right])- ord("A")] += 1
            length = right - left + 1
            max_char = max(count)

            if length - max_char <= k:
                res = max(res, length)
                right += 1
            else:
                while length - max_char > k:
                    count[ord(s[left])- ord("A")] -= 1
                    left += 1
                    length = right - left + 1
                    max_char = max(count)
                right += 1
         
        return res
        