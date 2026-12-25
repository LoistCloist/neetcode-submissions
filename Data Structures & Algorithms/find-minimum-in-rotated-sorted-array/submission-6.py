class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums)-1
        while left < right:
            if nums[left] <= nums[right]: # sorted
                return nums[left]
            mid = (left + right) //2 

            if nums[mid] >= nums[left]: #in the left sorted array
                # search right sorted
                left = mid + 1
            else:
                right = mid 
        return nums[left]
