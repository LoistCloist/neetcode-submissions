class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Use hashset
        nums_set = set(nums)
        longest = 0
        for num in nums:
            # Ensures that we're only processing the start of the sequence.
            if num-1 not in nums_set:
                curr = num
                count = 1
                while curr+1 in nums_set:
                    count += 1
                    curr += 1
                longest = max(longest, count)
        return longest