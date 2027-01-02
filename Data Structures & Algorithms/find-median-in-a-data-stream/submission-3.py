class MedianFinder:

    def __init__(self):
        self.min_heap = []
        self.max_heap = []

    def addNum(self, num: int) -> None:
        
        if len(self.max_heap) == 0 or num <= -self.max_heap[0]:
            heapq.heappush(self.max_heap, -num)
        else:
            heapq.heappush(self.min_heap, num)
        
        if len(self.max_heap) - 1 > len(self.min_heap):
            top = -heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, top)
        elif len(self.min_heap) > len(self.max_heap):
            top = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -top)

    def findMedian(self) -> float:
        l = len(self.max_heap)
        r = len(self.min_heap)

        if (l+r) % 2 != 0:
            return -self.max_heap[0]
        else:
            return (-self.max_heap[0] + self.min_heap[0])/2 