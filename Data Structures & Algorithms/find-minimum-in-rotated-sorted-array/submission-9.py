class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
        * 題目: 給你一個整數陣列他具備升序的性質，他會旋轉 n 次，每一次旋轉都會把最後一個數字放到前面。 回傳整個陣列最小的數字，
        必須是  T:O(logN)。
        * 想法: 題目既然是 logN 的限制，代表我們每做一次操作可以讓 n 少一半。 代表可以使用 binary search，那正常的BS 通常是要有排序
        過的，那這題目的 list是會旋轉，代表最小值不一定在左邊，所以我們要判斷哪裡會出現最小值，透過觀察，可以發現最小值出現的地方有兩種
        情況，第一種就是完全沒有旋轉過，由小到大的排序，那最小值就會再左邊。 另一個是在被旋轉過的陣列，可能出現的地方是斷裂的地方，所以
        尋找斷裂的地方就會出現最小值。可以知道的事，這個陣列被旋轉過後，可能出現的情況是左邊是一個升序的排列，而右邊是斷裂，或反過來，
        所以只要判斷左邊是一個升序的排列，那斷裂點，也就是最小值就會在右邊。 複雜度 :T:O(log N), S:O(1)。 然後不斷的比較所有數值，
        直到 left > right 為止，因為代表所有元素都有跟res 比較過。
        """

        n = len(nums)
        left, right = 0, n-1
        res = float("INF")
        while left <= right:
            mid = (left + right) // 2
            res = min(res, nums[mid])

            if nums[left] <= nums[mid] <= nums[right]:
                right = mid - 1
            else:
                if nums[left] <= nums[mid]:
                    left = mid + 1
                else:
                    right = mid - 1
        

        return res