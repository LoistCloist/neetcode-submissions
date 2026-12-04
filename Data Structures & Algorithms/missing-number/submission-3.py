class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        expected = set(range(len(nums)+1))
        for i in expected:
            if i not in nums:
                return i
            