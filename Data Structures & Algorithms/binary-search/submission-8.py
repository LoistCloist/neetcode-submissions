class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo = 0
        hi = len(nums) - 1
        mid = len(nums) // 2
        found = 0
        while (lo <= hi):
            if nums[mid] > target:
                hi = mid - 1
                mid = hi // 2
            elif nums[mid] < target:
                lo = mid + 1
                mid = (lo+hi) // 2
            elif nums[mid] == target:
                return mid
        if (found == 0):
            return -1
        else:
            return mid