class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums) # O(n)
        # Create a set
        # For each num in nums, check if the set contains n-1.
        # While i + 1 exists, increment counter
        maxcount = 0
        for num in nums: 
            if num-1 not in numset:
                i = num
                count = 1
                while i+1 in numset:
                    count += 1
                    i += 1
                maxcount = max(maxcount, count)
        return maxcount
        