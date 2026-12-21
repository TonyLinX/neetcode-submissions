class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if len(nums) == 1:
            return nums[0]
        elif len(nums) == 2:
            return max(nums[0], nums[1])

        def house_rob(start: int, end: int) -> int:
            n = end - start + 1
            if n == 2:
                return max(nums[start], nums[end])
            dp = [0] * n
            dp[0] = nums[start]
            dp[1] = max(nums[start+1],nums[start])
            for i in range(2, n):
                dp[i] = max(dp[i-1], dp[i-2] + nums[start+i])
            
            return dp[n-1]
        
        return max(house_rob(0, n-2), house_rob(1, n-1))