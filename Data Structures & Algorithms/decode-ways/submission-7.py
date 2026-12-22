class Solution:
    def numDecodings(self, s: str) -> int:
        """
        * 題目: 給你一個字串，由大寫字母組成，可以對應 1 ~ 26，那給你一個數字字串
        回傳有多少種 decode 的方式。
        * 想法: 我的想法就是 你每次都可以選擇抓1位數or 2位數去做 decode，
        """
        n = len(s)
        
        if n == 1:
            if 1<= int(s[0]) <= 26:
                return 1
            else:
                return 0
        elif n == 2:
            _res = 0
            if 1 <= int(s[0]) <= 26 and 1 <= int(s[1]) <= 26:
                _res += 1
            if 10 <= int(s[:]) <= 26:
                _res += 1
            return _res

        dp = [0] * n
        if 1<= int(s[0]) <= 26:
            dp[0] = 1
        else:
            dp[0] = 0
        
        _res = 0
        if 1 <= int(s[0]) <= 9 and 1 <= int(s[1]) <= 9:
            _res += 1
        if 10 <= int(s[0:2]) <= 26:
            _res += 1

        dp[1] = _res

        for i in range(2, n):
            if 1<= int(s[i]) <= 26:
                dp[i] += dp[i-1]
            if 10 <= int(s[i-1:i+1]) <= 26:
                dp[i] += dp[i-2]

        return dp[n-1]
    
        
        
        