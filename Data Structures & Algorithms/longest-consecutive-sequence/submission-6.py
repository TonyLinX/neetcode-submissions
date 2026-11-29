class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        * 核心: 給你一個整數陣列 nums, 回傳一個最長的連續的序列，連續的序列是指說，不管原本整數陣列的順序，只要裡面出現的數字，能排出比前一個還大1
        的序列，然後要最長的。必須是 T:O(N)
        * 想法:
            * 有解: 由於不需要管原本的順序，那要如何找到最長的序列，就是序列的頭，是不是頭，就需要判斷這個數字，前一個數字是否存在，所以一開始，需要
            用 SET 紀錄該陣列的數字哪些存在，如果這個 index 的數字 -1 ，是出現在 set 哩，代表這個數字就不會是頭，就跳一下個，如果不存在，就代表
            這個數字可以是頭，那就開始該數字一直+1，直到+1後的數字不出現在 set，同時記錄該長度，保留最大長度。 這樣也就是 T:O(N), S:O(N)
        """

        seen = set()


        for num in nums:
            seen.add(num)

        n = len(nums)
        res =  0
        for i in range(0, n):
            if nums[i] - 1 in seen:
                continue
            count = 1
            temp = nums[i]
            while temp + 1 in seen:
                temp += 1
                count += 1
            res = max(res, count)


        return res 

                    
        