import heapq
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # This looks like a maxheap question
        # Need to refresh heap 
        myheap = []
        mydict = defaultdict(lambda: 0)
        # Count them
        for num in nums:
            mydict[num] += 1
        for key, val in mydict.items():
            heapq.heappush(myheap, (-val, key))
        result = []
        counter = 0
        while myheap and counter < k:
            result.append(heapq.heappop(myheap)[1])
            counter += 1
        return result