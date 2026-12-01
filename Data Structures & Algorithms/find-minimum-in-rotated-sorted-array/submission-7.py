class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
        * 題目: 給你一個整數陣列他具備升序的性質，他會旋轉 n 次，每一次旋轉都會把最後一個數字放到前面。 回傳整個陣列最小的數字，
        必須是  T:O(logN)。
        * 想法: 題目既然是 logN 的限制，代表我們每做一次操作可以讓 n 少一半。 代表可以使用 binary search，那正常的BS 通常是要有排序
        過的，那這題目的 list是會旋轉，代表最小值不一定在左邊，所以我們要判斷哪裡會出現最小值，可以看 [3,4,5,6,1,2]，可以發現 
        3 4 5 6 還是一個升序而 1 2 也是，但 mid 5 -> right 2 並不是代表說頭就在這裡。所以當 mid -> right 不是一個升序，代表
        最小值在這裡，那如果是 [5,6,1,2,3,4] ， 可以看到 mid-> right 本身就是一個升序所以說，所以最小值不會在右邊，但本身　mid 
        也可以是最小值，丟掉右邊變成 5 6 1 下去找。 所以我們可以用一個變數去記錄所有遍歷到的數字哪一個最小，結束的條件是
        while left <= right，因為就算到最後一個，還是要繼續比較。為了避免mid 被中途丟棄，所以每次都會去比較 mid 是否是最小
        res = min(res, nums[mid])，先做完這樣才可以捨棄， left = mid + 1，  right = mid-1。
        複雜度就會是 T:O(log n) 因為每操作一次就會少一半。 S:O(1)。
        """

        
        # res = float("INF")

        # n = len(nums)

        # left, right = 0, n-1

        # while left <= right:
        #     mid = (left + right) // 2
        #     res = min(res, nums[mid])
            
        
        #     if nums[mid] > nums[right]:
        #         left = mid + 1
        #     else:
        #         right = mid - 1

        
        # return res

        n = len(nums)

        left, right = 0, n-1
        res = float("INF")
        while left <= right:
            mid = (left + right) // 2
            res = min(res, nums[mid])

            if nums[left] <= nums[mid] <= nums[right]:
                right = mid - 1
                
            elif nums[left] <= nums[mid]:
                left = mid + 1
            else:
                right = mid - 1
        
        return res
