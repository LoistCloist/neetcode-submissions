import heapq
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Set up a frequency array of length nums + 1.
        count = defaultdict(int)
        freq = [[] for i in range(len(nums)+1)]
        for num in nums:
            count[num] += 1
        for num, cnt in count.items():
            freq[cnt].append(num)
        res = []
        for i in range(len(freq)-1, -1, -1):
            for j in range(len(freq[i])):
                if len(res) == k:
                    return res
                res.append(freq[i][j])
        return res
