class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        seen = set(nums)
        res = 0
        for num in seen:
            if num-1 in seen:
                continue
            temp = 0
            while num in seen:
                temp += 1
                num += 1
            
            res = max(res, temp)

        return res