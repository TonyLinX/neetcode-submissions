class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        """

        nums = sorted(nums)
        n = len(nums)
        res = []
    
        for i in range(0, n):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            target = -nums[i]
            group = self.twoSum(nums, target, i+1, n-1)
            print(group)
            for g in group:
                res.append(g)
        
        return res

    def twoSum(self, nums: List[int], target: int, left: int, right:int) -> List[List[int]]:
        _res = []
        while left < right:
            if nums[left] + nums[right] < target:
                left += 1
                continue
            elif nums[left] + nums[right] > target:
                right -= 1
                continue
            elif nums[left] + nums[right] == target:
                _res.append([-target, nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left-1]:
                    left += 1
                while left < right and nums[right] == nums[right+1]:
                    right -= 1
        
        return _res
                

