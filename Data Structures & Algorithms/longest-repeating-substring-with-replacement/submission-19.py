class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)

        left = right = 0
        count = [0] * 128
        res = 0
        while right < n:
            length = right - left + 1
            count[ord(s[right])] += 1
            max_char = max(count)
            if length - max_char <= k:
                res = max(res, length)
                right += 1
                continue

            while left < right and length - max_char > k:
                print(left, right)
                count[ord(s[left])] -= 1
                left += 1
                length = right - left + 1
                max_char = max(count)
                
            right += 1

        return res