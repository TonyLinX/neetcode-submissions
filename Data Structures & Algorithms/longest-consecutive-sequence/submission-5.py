class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        * 核心: 給你一傳整數陣列，回傳最大的連續的序列。複雜度必須是T:O(N)
        * 想法:
            * 有解: nums 長度可能為 0，包含負數。 簡單來說，你要確定這個數字是不是可以作為開頭，如果他的前面數字存在，他就不會是頭，就跳下一個。
            所以前面我必須先用 set  去紀錄，所有數字存在與否，這樣之後查詢都是 O(1)。 複雜度 T:O(N),S:O(N)
            * 無解: 不可能
        """

        seen = set()

        for num in nums:
            seen.add(num)

        n = len(nums)
        res = 0
        for i in range(n):
            if (nums[i] - 1) in seen:
                continue
            count = 1
            while nums[i] + 1 in seen:
                count += 1
                nums[i] += 1
                
            res = max(res, count)
        
        return res


                    
        