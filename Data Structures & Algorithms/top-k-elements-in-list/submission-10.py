class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        """
        freq = defaultdict(int)
        count = []
        
        for num in nums:
            freq[num] += 1
        
        for num, c in freq.items():
            count.append((c, num))

        heapq.heapify(count)
        n = len(count)
        number = n - k

        for i in range(0, number):
            heapq.heappop(count)

        res = []

        for t in count:
            res.append(t[1])


        return res