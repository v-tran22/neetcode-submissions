class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)
        #Count Occurences
        

        minHeap = []
        for num in count.keys():
            heapq.heappush(minHeap, (count[num], num))
            if len(minHeap) > k:
                heapq.heappop(minHeap)
         #Minheap by default so by popping top eacch time, we remove
         #The least frequent each time

        res = []
        for i in range(k):
            res.append(heapq.heappop(minHeap)[1])
        #Actually popping from heap k times to grab the max 
        #Frequent times
        return res