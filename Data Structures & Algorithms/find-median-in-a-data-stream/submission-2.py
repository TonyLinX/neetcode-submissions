class MedianFinder:

    def __init__(self):
        self.max_heap = []
        self.min_heap = []

    def addNum(self, num: int) -> None:
        
        if len(self.max_heap) == 0 or num < -self.max_heap[0]:
            heapq.heappush(self.max_heap, -num)
        else:
            heapq.heappush(self.min_heap, num)
            
        
        if len(self.max_heap) - 1 > len(self.min_heap):
            top = -self.max_heap[0]
            heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, top)

        elif len(self.min_heap) > len(self.max_heap):
            top = self.min_heap[0]
            heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -top)
        

    def findMedian(self) -> float:

        n, m = len(self.max_heap), len(self.min_heap)

        if (n+m) %2 == 0:
            return (-self.max_heap[0] + self.min_heap[0]) /2
        else:
            return -self.max_heap[0]
        
        