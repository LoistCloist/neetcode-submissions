class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums)-1
        # [2, 3, 4, 5, 1]
        # [4, 5, 1, 2, 3]
        res = nums[0]
        while left <= right:
            if nums[left] < nums[right]:
                res = min(res, nums[left])
                break

            mid = (left + right) // 2

            res = min(res, nums[mid])
            if nums[mid] >= nums[left]:
                # search right
                left = mid+1
            else:
                # search left
                right = mid-1
        # Why do we need the mins?
        return res