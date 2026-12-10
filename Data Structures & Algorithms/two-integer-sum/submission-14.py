class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dicty = {}
        n = len(nums)

        for i in range(0, n):
            if target - nums[i] in dicty:
                return [dicty[target - nums[i]], i]
            dicty[nums[i]] = i

        return None
