class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        * 核心: 給你一個字串，以及整數 k，整數k 代表可以替換的次數，然後回傳一個經過k次替換字母的操作後最長的子字串。
        * 想法: 字串最小是 1，替換字母最小是 0，如果k 大於字串長度，救回還字串長度。 竟然是爪子字串，依樣可以用 sliding window的
        方式，left=right=0，只要符合 right 就可以不斷的往右擴展，如何判斷符合，就是目前子字串總長度，去剪掉最大的字母數量，剩餘
        的數量是<=k，那就代表還是符合目標的字串標準，所以我們需要一個dict 去記錄每一個字母的數量，並找到最大的字母數量。如果剩餘
        超過 k ,left -= 1 縮短字母。
        """


        n = len(s)

        if k >= n:
            return n

        left, right = 0, 0
        s = s.lower()
        count = [0] * 26
        res = 0
        while right < n:
            length = right-left +1
            print(right)
            count[ord(s[right]) - ord("a")] += 1
            max_ch =  max(count)

            if length - max_ch <= k:
                right += 1
                res = max(res, length)
                continue

            while length - max_ch > k:
                count[ord(s[left]) - ord("a")] -= 1
                left += 1
                length = right-left +1
                max_ch =  max(count)
            right += 1

        return res
        
        