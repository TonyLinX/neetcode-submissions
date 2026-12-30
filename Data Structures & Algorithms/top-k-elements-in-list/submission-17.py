class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        dicty = defaultdict(int)

        for num in nums:
            dicty[num] += 1
        
        freq = []
        for num, count in dicty.items():
            freq.append((count , num))

        M = len(dicty)
        heapq.heapify(freq)

        for i in range(M-k):
            heapq.heappop(freq)
        
        res = []
        for t in freq:
            res.append(t[1])


        return res