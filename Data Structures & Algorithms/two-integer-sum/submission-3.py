from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # target - num == num index (point back to matching index)
        exists = defaultdict(int)
        for idx, num in enumerate(nums):
            if num in exists:
                return sorted([idx, exists[num]])
            exists[target - num] = idx
        
