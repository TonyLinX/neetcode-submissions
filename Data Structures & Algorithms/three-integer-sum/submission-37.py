class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        
        nums = sorted(nums)

        def two_sum(target: int, start: int) -> List[List[int]]:
            left, right = start, n-1
            _res = []
            while left < right:
                if nums[left] + nums[right] == target:
                    _res.append([-target, nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left-1]:
                        left += 1

                    while left < right and nums[right] == nums[right+1]:
                        right -= 1
                elif nums[left] + nums[right] < target:
                    left += 1
                else:
                    right -= 1

            return _res

        res = []
        for i in range(n):
            if i == 0 or nums[i] != nums[i-1]:
                target = -nums[i]
                temp = two_sum(target, i+1)

                for t in temp:
                    res.append(t)

        return res