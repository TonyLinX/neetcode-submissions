class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = defaultdict(int)
        for num in nums:
            freq[num] += 1
        temp = []

        for key, val in freq.items():
            temp.append((val, key))

        n = len(freq)
        l = n - k

        heapq.heapify(temp)


        for i in range(l):
            heapq.heappop(temp)
        

        res = []

        for t in temp:
            res.append(t[1])

        return res

