class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        * 題目: 給你一個由小到大的陣列，旋轉過幾次，然後給你一個 target，回傳 target 的 index or -1 。
        * 想法: 找得到回傳 index，找不到回傳 -1。 首先要符合 logN 所以可以用BS。 那這個 target 可能存在也可能不存在，所以說剩下最後
        一個元素還是要比對，所以會是 while left <= right。 每一次都會比較 mid 是不是就是 target，不是的話她會出現在哪邊。
        有兩種情況第一種就是沒有被旋轉過的陣列，那 target 在右邊還是左邊，就看他是比 num[mid] 大還是小。另一種情況就是旋轉過的陣列，
        旋轉過的陣列一定有一邊是有順序排列沒有斷裂的，那我們可以從這裡得知，如果說左邊有順序，那 target 在這個區間裡面，那 target 就
        在左邊，反之就在右邊。 倒過來，如果是右邊有順序， target 在這個區間，那 target 就在右邊，反之在左邊。 
        複雜度: T:O(N), S:O(1)。  每一次操作都有比較過 mid 是不是答案，所以才可以捨棄。
        """
        n = len(nums)
        left, right = 0, n-1

        while left <= right:
            mid = (left+right)//2
            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid] <= nums[right]:
                if nums[left] <= target <= nums[mid]:
                    right = mid - 1
                else:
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


