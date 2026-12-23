class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        n = len(s)
        dp = [False] * (n+1)

        dp[0] = True


        for i in range(1, n+1):

            for word in wordDict:
                k = len(word)
                if i >= k and s[i-k:i] == word and dp[i-k]:
                    dp[i] = True

        

        return dp[n]