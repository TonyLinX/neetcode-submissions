class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        * 題目: 給你一個由小到大的陣列，選轉過幾次，然後給你一個 target，回傳 target 的 index or -1 。
        * 想法: 找得到回傳 index，找不到回傳 -1。 首先要符合 logN 所以可以用BS。 那這個 target 可能存在也可能不存在，所以說剩下最後
        一個元素還是要比對，所以會是 while left <= right。 每一次都會比較 mid 是不是就是 target，不是的話她會出現在哪邊。
        有兩種情況沒斷裂跟有斷裂，如果 nums[mid] < target <nums[right]，代表的意思就是在右邊，另一種情況就是右邊有斷裂，然後 target
        小於 nums[right]那還是在右邊。 複雜度:Ｔ：Ｏ（Ｎ）Ｓ：Ｏ（１）
        """

        n = len(nums)

        left, right = 0, n-1
        

        # while left <= right:
        #     mid =  (left + right) // 2
        #     if nums[mid] == target:
        #         return mid
        #     if nums[mid] <= target <= nums[right] or (nums[mid] > nums[right] and (target <= nums[right] or target >= nums[mid])):
        #         left = mid + 1
        #     else:
        #         right = mid -1


        # return -1

        while left <= right:
            mid = (left + right) // 2
            if target == nums[mid]:
                return mid

            if nums[left] <= nums[mid] <= nums[right] and target <= nums[mid]:
                right = mid - 1
            elif nums[left] <= nums[mid] <= nums[right] and target >= nums[mid]:
                left = mid + 1
            elif nums[left] <= nums[mid]:
                if nums[left] <= target <= nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            elif nums[mid] <= nums[right]:
                if nums[mid] <= target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1
        


