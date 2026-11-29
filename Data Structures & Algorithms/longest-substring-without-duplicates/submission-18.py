class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        * 核心: 給你一個字串，找到最長且不重複的子字串
        * 想法:
            * 有解: 可以用 sliding window 的技巧，left right 都是從 index 0，開始，如果目前這樣的子字串符合不重複的條件， right += 1，延長字串
            再重新比對是否合法，不合法就是 left -= 1 拿掉字串的頭字母，如果一掉該字母可以變符合，就不用縮，所以我們需要一個 dict
            來記錄目前子字串字母個別是幾個。 首先我本來是想要用 set，但是我不會 remove ，也不知道這樣的操作複雜度是多少，所以用
            更熟悉的dict。 複雜度為 T:O(N), S:O(1)，因為字串是由 256 的ASCII 組成
        """

        # n = len(s)

        # freq = defaultdict(int)

        # left, right =  0, 0
        # res = 0
        # while right < n:
        #     if freq[s[right]] == 0:
        #         freq[s[right]] += 1
        #         count = right - left + 1
        #         res = max(res, count)
        #         right += 1
        #     else:
        #         while freq[s[right]] != 0:
        #             freq[s[left]] -= 1
        #             left += 1
            

        # return res
        
        n = len(s)

        seen = set()

        left, right = 0, 0
        res = 0
        while right < n:
            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            seen.add(s[right])
            length = right - left + 1
            res = max(res, length)
            right += 1



        return res