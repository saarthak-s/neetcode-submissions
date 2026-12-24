class MedianFinder:

    def __init__(self):
        self.lis = []
        

    def addNum(self, num: int) -> None:
        self.lis.append(num)
        self.lis = sorted(self.lis)
        return

    def findMedian(self) -> float:
        l = len(self.lis)
        print(self.lis[l//2])
        if l%2 != 0:
            return self.lis[l//2]
        else:
            return (self.lis[l//2]+self.lis[(l//2)-1])/2
        
        