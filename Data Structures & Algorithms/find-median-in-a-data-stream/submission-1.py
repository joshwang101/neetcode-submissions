class MedianFinder:

    def __init__(self):
        self.small = [] # maxHeap
        self.large = [] # minHeap

    def addNum(self, num: int) -> None:
        if self.large and num > self.large[0]:
            heapq.heappush(self.large, num)
        else:
            heapq.heappush(self.small, -num)

        if len(self.small) == len(self.large) + 2:
            heapq.heappush(self.large, -1 * heapq.heappop(self.small))
        if len(self.large) == len(self.small) + 2:
            heapq.heappush(self.small, -1 * heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -1 * self.small[0]
        elif len(self.large) > len(self.small):
            return self.large[0]
        return (-1 * self.small[0] + self.large[0]) / 2.0
        