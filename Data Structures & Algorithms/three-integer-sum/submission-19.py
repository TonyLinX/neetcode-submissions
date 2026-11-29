class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        * 核心: 給你一個整數陣列，找到所有組合符合 nums[i] + nums[j] + nums[k] == 0。 然後 i, j and k are all distinct。每一個組合是要
        回傳 數字不是 i, j, k， 且組合不能重複且沒有順序差別。
        * 想法: 
            * 有解: 整數陣列最少有 3個，有包含負數。 nums[i] + nums[j] = -nums[k]， 把 -nums[k] 變成 target 就會變成 two sum，然後要避免
            重複，所以我就是一個遍歷nums每一個數字作為 target， 然後從他後面開始找是否有符合 target 的組合，加到答案裡面。只能往後找不能往前找，
            這樣就可以避免重複，但有另一個重複的問題是假設 -1 作為 target 組合有-1, 0, 1， 0作為 target 也有 0, 1, -1 這樣是重複的，目前我只
            想到先用排序把找到組合變成 -1, 0, 1，然後轉成 tuple，存在set，如果有就不加，如果沒有就加入答案，把這種重複拿掉。或者最一開始就排序
            由小到大，這樣也可以避免前所說的重複問題。
        """

        nums = sorted(nums)
        seen = set()
        res = []
        n = len(nums)

        def twosum(target: int, start: int) -> List[List[int]]:
            seen_ = set()
            finished = set()
            res_ = []
            for j in range(start, n):
                
                if nums[j] in finished:
                    continue
                


                if target - nums[j] not in seen_:
                    seen_.add(nums[j])
                    continue
                
                res_.append([-target, target - nums[j], nums[j]])
                
                finished.add(nums[j])


            return res_


        for i in range(0, n):
            target = -nums[i]
            if target in seen:
                continue


            temp = twosum(target, i+1)
            
            seen.add(target)
            for t in temp:
                res.append(t)
            
        

        return res