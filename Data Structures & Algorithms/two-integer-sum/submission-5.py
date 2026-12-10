
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        exists = defaultdict(lambda: -1)
        for idx, num in enumerate(nums):
            if exists[num] != -1:
                return [exists[num], idx]
            exists[target - num] = idx
