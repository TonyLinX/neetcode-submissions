class Solution:
    def characterReplacement(self, s: str, k: int) -> int: 
        left, right = 0, 0
        n = len(s)
        res = 0
        count = [0] * 128

        while right < n:
            count[ord(s[right])] += 1
            max_char = max(count)
            length = right-left + 1
            
            if length - max_char <= k:
                res = max(res, length)
            else:
                while length - max_char > k:
                    count[ord(s[left])] -= 1
                    left += 1
                    max_char = max(count)    
                    length = right-left + 1

            right += 1
        

        return res