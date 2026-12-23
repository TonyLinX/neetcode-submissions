class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        max_dp = [1] * n
        min_dp = [1] * n

        max_dp[0] = nums[0]
        min_dp[0] = nums[0]
        if n == 1:
            return max_dp[0]

        res = float("-INF")

        for i in range(1, n):
            max_dp[i] = max(nums[i], max_dp[i-1] * nums[i], min_dp[i-1] * nums[i])
            min_dp[i] = min(nums[i], min_dp[i-1] * nums[i], max_dp[i-1] * nums[i])
            res = max(res, max_dp[i])

        return res