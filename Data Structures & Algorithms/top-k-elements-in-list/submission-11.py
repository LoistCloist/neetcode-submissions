import heapq
from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Heapq with (count, num)
        top = []
        count = defaultdict(int)
        for num in nums:
            count[num] += 1
        transformed_count = [(-elem[1], elem[0])for elem in count.items()]
        heapq.heapify(transformed_count)
        for _ in range(k):
            top.append(heapq.heappop(transformed_count)[1])
        return top