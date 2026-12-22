class Solution:
    def climbStairs(self, n: int) -> int:
        """
        * 題目: 給你一個 數字 n 代表 n 階梯樹的樓梯，你只能爬1階層or2階層。回傳
        有多少種方式可以到達頂端。
        * 想法: 從第 0 層開始， 每一層選擇都是爬 1 or 2 階層。 假設從第 0 街開始
        爬，爬到第 1 階只有一種方法，爬到第二階有兩種方法。 爬到第 3 階，是不是
        只可能從第 1 階跟 第 2 接爬上來。 所以可以由前面的子問題來組合推導後面
        的大問題。T: O(N), S:O(N)
        """
        if n == 1:
            return 1
        elif n==2:
            return 2

        dp = [0] * (n+1)

        dp[1] = 1
        dp[2] = 2

        for i in range(3, n+1):
            dp[i] = dp[i-1] + dp[i-2]

        return dp[n]