class Solution:
    def minWindow(self, s: str, t: str) -> str:
        """
        * 題目: 給你兩個字串，這些字串是由大寫字母跟小寫字母組成。且大小寫要區分。 找到最短的 s 子字串，要包含所有 t 的字母，連字母數量都要相同。不只
        是種類。
        * 想法: 可以用 2 個 set 同時記錄，一個 count_t 紀錄字母的數量，count_s 紀錄目前的window 字母數量是多少。 所以用left, right 維護 window，
        用 tasks 表達 t 的字母種類，用 finished 表達，目前 window 已完成多少個字母種類，當 finished == tasks，代表目前的 window 已經合法，更新答案，
        那就開始縮減子字串(left+=1)，判斷是否還是合法的 window，如果合法就更新長度答案，如果不合法，就要 finished -=1，繼續 right+=1 拓展 window 直到
        合法。 結束條件 while right < n:， T:O(N+M). S:O(N+M)
        """

        n, m = len(s), len(t)
        count_s, count_t = [0]*128, [0] *128
        finished = 0

        for c in t:
            count_t[ord(c)] += 1
        tasks = 0
        for num in count_t:
            if num > 0:
                tasks += 1
        left, right = 0, 0
        start, end = float("INF"), float("INF")
        length = float("INF")
        while right < n:
            c = s[right]
            count_s[ord(c)] += 1
            if count_t[ord(c)] > 0:
                if count_s[ord(c)] == count_t[ord(c)]:
                    finished += 1
                    while finished == tasks:
                        if length > (right - left + 1):
                            length = (right - left + 1)
                            start = left
                            end = right + 1
                        else:
                            c_left = s[left]
                            count_s[ord(c_left)] -= 1
                            left += 1
                            if count_t[ord(c_left)] == 0:
                                continue
                            else:
                                if count_s[ord(c_left)] < count_t[ord(c_left)]:
                                    finished -= 1
            right += 1

        return s[start:end] if start!=float("INF") else ""
                    
                    

                
        