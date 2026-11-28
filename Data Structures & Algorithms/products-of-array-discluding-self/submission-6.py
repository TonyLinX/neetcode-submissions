class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        * 核心: 給你一個整數陣列，回傳一個整數陣列，每一個元素是整個陣列相乘但不包含該位置的元素。並且T:O(N)
        * 想法:
            * 有解: 每一個最少有兩個數字，有包含負數。 可以使用 prefix product，與 sufix product， 因為每一個元素都是除了該位置之外，都是
            從右邊頭一路往右邊相乘直到該元素的前一個 乘上 左邊尾一路向左邊乘直到該元素前一個， 這樣複雜度 T:O(N), S:O(N)。
            * 無解: 不可能。
        """
        n = len(nums)
        prefix = [1] * n
        suffix = [1] * n
        res = [1] * n

        temp = 1
        for i in range(1, n):
            temp *= nums[i-1]
            prefix[i] = temp
        


        temp = 1
        for i in range(n-2, -1, -1):
            temp *= nums[i+1]
            suffix[i] = temp
        
    

        for i in range(n):
            res[i] = prefix[i] * suffix[i]


        return res


