class Solution:
    def numDecodings(self, s: str) -> int:
        """
        
        """

        n = len(s)

        dp = [0] * (n+1)

        dp[0] = 1
        dp[1] = 1 if s[0] != "0" else 0
        

        for i in range(2, n+1):
            cur = 0
            # 長度 1
            if "1" <= s[i-1:i] <= "9":
                cur += dp[i-1]
            
            # 長度 2
            if "10" <= s[i-2:i] <= "26":
                cur += dp[i-2]
            
            dp[i] = cur

    

        return dp[n]
                