class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        * 核心: 給你一個整數陣列，找到所有組合是符合 nums[i] + nums[j] + nums[k] == 0。 i ,j, k 是不能重複的。 然後這些組合沒有順序之分，所以
        要避免重複的組合。
        * 想法: 可以變成 nums[i] + nums[j] == -nums[k]， -nums[k] = target，就會變成 two sum， 但是這裡有多種組合，且不能重複。 所以必須先排序
        ，然後每一個數值都作為 target，去往後找出符合 two sum 的組合， 那只要該數值處理過就不用再做一次。 然後當是多個組合且有排序的 two sum，最
        好的方法是用 two point，因為 left 與 right 相加如果比 target 小，就動 left，如果大就動 right，當 == 就直接加入組合，然後left-=1,
        right -=1，不過為了避免重複， left 要一直往右直到找到跟原本數值不同的數值， right 則是往左做一樣的事情。
        """
        nums = sorted(nums)
        res = []
        print(nums)
        n = len(nums)
        def twosum(target: int, start: int) -> List[List[int]]:
            res_ = []
            left, right = start, n-1
            
            while left < right:
                while left < right and (nums[left] + nums[right] != target):
                    if (nums[left] + nums[right]) < target:
                        left += 1
                    elif (nums[left] + nums[right]) > target:
                        right -= 1
                
                if left >= right:
                    break
                
                res_.append([-target, nums[left], nums[right]])
                
                left += 1
                right -= 1
                
                while left < right and (nums[left] == nums[left-1]):
                    left += 1
                while left < right and (nums[right] == nums[right+1]):
                    right -= 1

                
            
            return res_

            
        for i in range(0, n):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            target = -nums[i]
            temp = twosum(target, i+1)
            for t in temp:
                res.append(t)

        return res
