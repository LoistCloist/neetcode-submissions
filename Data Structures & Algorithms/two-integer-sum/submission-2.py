from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Store mydict[target-num] = (index, num)
        mydict = defaultdict(lambda: (-222, -222))
        for i in range(len(nums)):
            if mydict[nums[i]][1] == target - nums[i]:
                return [mydict[nums[i]][0], i]
            mydict[target - nums[i]] = (i, nums[i])