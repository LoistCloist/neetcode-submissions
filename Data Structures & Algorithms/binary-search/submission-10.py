class Solution:
    def search(self, nums: List[int], target: int) -> int:
        hi = len(nums)-1
        mid = len(nums) // 2
        lo = 0
        while lo <= hi:
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                hi = mid-1
                mid = (lo + hi) // 2
            else:
                lo = mid+1
                mid = (lo+hi) // 2
        return -1