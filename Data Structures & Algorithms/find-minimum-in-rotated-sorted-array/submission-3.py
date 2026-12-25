class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums)-1
        while left < right:
            if nums[left] <= nums[right]:
                return nums[left]
            mid = (left+right) // 2
            # Case 1: in right sorted array
            if nums[mid] >= nums[left]: # in left sorted array
                left = mid + 1
            else:
                right = mid
        return nums[left]