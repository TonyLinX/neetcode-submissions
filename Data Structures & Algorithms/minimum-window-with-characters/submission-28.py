class Solution:
    def minWindow(self, s: str, t: str) -> str:
        dict_s = defaultdict(int)
        dict_t = defaultdict(int)

        for c in t:
            dict_t[c] += 1
        
        tasks = len(dict_t)
        
        n = len(s)
        left, right = 0, 0
        length = float("INF")
        start = float("INF")
        end = float("INF")
        finished = 0

        while right < n:
            dict_s[s[right]] += 1
            if dict_s[s[right]] == dict_t[s[right]]:
                finished += 1
                while finished == tasks:
                    if right - left + 1 < length:
                        length = right - left + 1
                        start = left
                        end = right+1
                    left_char = s[left]
                    dict_s[left_char] -= 1
                    left += 1
                    if dict_s[left_char] < dict_t[left_char]:
                        finished -= 1
            right += 1

        return s[start:end] if start != float("INF") else ""