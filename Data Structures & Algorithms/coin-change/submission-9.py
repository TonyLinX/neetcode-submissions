class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        """
        * 題目: 給你一個硬幣種類的 list，給你總total，回傳最少的硬幣組合如果都沒有組合就回傳 -1。
        * 想法: 假設只有 1 塊， 那可以用哪些硬幣去組成1塊錢，有組合就是這個數量，沒有組合就是 -1。 當事 2塊錢，是不是剛好 1塊錢可以用，那具體有多少數量
        就是過去 1 塊錢的數量再加上目前的這個 1 塊錢就是 2  塊錢會有的數量。 所以 dp[i] 代表的是 i 塊錢下，最少硬幣的數量
        """

        dp = [-1] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount+1):
            temp = float("INF")
            for coin in coins:
                if i >= coin and dp[i-coin] != -1:
                    temp = min(temp, dp[i-coin] + 1)

            if temp != float("INF"):
                dp[i] = temp

        return dp[amount]
        