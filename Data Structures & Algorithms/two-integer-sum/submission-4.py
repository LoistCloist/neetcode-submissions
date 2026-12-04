
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # [target - num] = num's index
        exists = defaultdict(lambda: -1)
        for idx, num in enumerate(nums):
            if exists[num] != -1:
                return sorted([idx, exists[num]])
            exists[target-num] = idx