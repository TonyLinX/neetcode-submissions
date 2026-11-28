class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """
        * 核心: 給你一個整數陣列，找到兩個bar，圍起來能裝最多水。
        * 想法:
            * 有解: bar 高度最小是 0，一定會有兩個 bar。 裝水量就是 高*寬， 那從最寬開始，當縮短寬時，保留最高的 bar，縮短比較短的 bar，才有
            機會得到更大的空間。 複雜度: T:O(N), S:O(1)
        """

        n = len(heights)

        left, right = 0, n-1
        res = float("-inf")

        while left < right:
            w = right - left
            h = min(heights[left], heights[right])
            temp = w*h
            res = max(temp, res)
            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1

        return res
        