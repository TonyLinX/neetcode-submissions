class Solution:
    def minWindow(self, s: str, t: str) -> str:
        """
        * 題目: 給你兩個 strings s and t，回傳一個最短的子字串，這個子字串是要包含所有 t 的字母。 如果這個子字串不存在，回傳""。
        兩個字串最短都是 1， 但可能 s 比 t 還短。 這些字串由大小寫組合
        * 想法: 如果 s 比 t 還短就直接回傳 ""，找子字串的可以用 sliding window 的技巧，用一個  dict 紀錄 t 字串每一個字母的數量
        ，並用len(dict) 去知道他總共有幾個字母需要被完成，然後用另一個 dict 去記錄目前在 s 上面的子字串每一個字母的數量，如果跟 t
        一樣就紀錄有一個字母已被完成，如果全都完成，就是其中一組解，但不是最短，所以需要 left += 1，縮短，看能不能找到更短的解，如果
        不行就 right += 1 繼續。 假設 n 與 m 的字串長度， n 比較的話複雜度: 是 T:O(2N) = T:O(N)，S:O(1) 因為都只是英文字母。
        """
        
        n, m = len(s), len(t)
        res = ""
        if n < m:
            return ""
        
        freq_s = defaultdict(int)
        freq_t = defaultdict(int)

        for c in t:
            freq_t[c] += 1
        
        tasks = len(freq_t)
        left, right = 0, 0
        finished = 0
        length = float("INF")
        start, end = float("INF"), float("INF")

        while right < n:
            freq_s[s[right]] += 1
            if freq_s[s[right]] == freq_t[s[right]]:
                finished += 1
                while finished == tasks:
                    if (right-left + 1) < length:
                        start, end = left, right
                        length = right-left + 1
                        # print(tasks, finished, start, end, length)
                    freq_s[s[left]] -= 1
                    # print(s[left], freq_s[s[left]])
                    if (s[left] in freq_t) and (freq_s[s[left]] < freq_t[s[left]]):
                        finished -= 1
                    
                    left += 1
            right += 1


        return s[start:end+1] if start!= float("INF") else ""

        
        