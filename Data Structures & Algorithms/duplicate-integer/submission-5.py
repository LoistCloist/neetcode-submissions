from collections import defaultdict
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mydict = defaultdict(bool)
        for num in nums:
            if mydict[num]:
                return True
            mydict[num] = True
        return False