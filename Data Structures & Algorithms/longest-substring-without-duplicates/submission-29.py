class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        n = len(s)
        left, right = 0, 0
        res = 0
        while right < n:
            if s[right] not in seen:
                seen.add(s[right])
                if right - left + 1 > res:
                    res = right - left + 1
                right += 1
            else:
                while s[right] in seen:
                    seen.remove(s[left])
                    left += 1
        return res