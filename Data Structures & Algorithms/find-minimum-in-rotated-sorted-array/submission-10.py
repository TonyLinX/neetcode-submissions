class Solution:
    def findMin(self, nums: List[int]) -> int:
        

        n = len(nums)
        left, right = 0, n-1
        res = float("INF")

        while left <= right:
            mid = (left+right) // 2
            res = min(res, nums[mid])

            # 移動
            if nums[left] <= nums[mid] <= nums[right]:
                right = mid - 1
            else:
                if nums[left] <= nums[mid]:
                    left = mid + 1
                else:
                    right = mid - 1

        return res