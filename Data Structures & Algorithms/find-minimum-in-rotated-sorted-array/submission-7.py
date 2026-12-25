class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums)-1
        lmax, rmax = 0, 0
        while left < right:
            mid = (left + right) // 2
            if nums[left] < nums[right]: # sorted
                return nums[left]
            if nums[mid] >= nums[left]: # in left sorted array, search right sorted.
                left = mid + 1
            else:
                right = mid
        return nums[left]
            