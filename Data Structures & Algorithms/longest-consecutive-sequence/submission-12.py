class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        exists = set(nums)
        longest = 0
        for i in range(len(nums)):
            if nums[i]-1 in exists: # THIS WAS KEY
                continue
            count = 0
            curr = nums[i]
            while curr in exists:
                count += 1
                curr += 1
            longest = max(longest, count)
        return longest