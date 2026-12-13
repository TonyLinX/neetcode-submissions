class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dicty = defaultdict(int)
        n = len(nums)

        for i in range(n):
            dicty[nums[i]] += 1
        
        count = []

        for key, value in dicty.items():
            count.append((value, key))
        
        heapq.heapify(count)

        number = len(dicty) - k

        for i in range(0, number):
            heapq.heappop(count)


        res = []

        for t in count:
            res.append(t[1])


        return res