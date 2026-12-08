class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        * 題目:
        * 想法: 使用 dict 紀錄每一個數字的數量， 然後使用 tuple 放到 list裡面， tuple[0] 為次數， 
        tuple[1] 為數字。 使用 minheap，minheap 對於 tuple 用第0 index 的數字做排序。 留下前 k 大
        就是刪掉 n - k 個，就會留下前 k 大數值。 
        """
        
        n = len(nums)
        freq = defaultdict(int)
        for i in range(0, n):
            freq[nums[i]] += 1
        
        
        temp = []
        for number, counts in freq.items():
            temp.append((counts, number))
        
        heapq.heapify(temp)

        for i in range(len(freq)-k):
            heapq.heappop(temp)

        res = []
        for t in temp:
            res.append(t[1])      
        
        return res