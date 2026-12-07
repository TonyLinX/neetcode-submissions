class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        freq = Counter(nums)
        temp = freq.most_common(k)
        
        res = []
        for t in temp:
            res.append(t[0])

    

        return res