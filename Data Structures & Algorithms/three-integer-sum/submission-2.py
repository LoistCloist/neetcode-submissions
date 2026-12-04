class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # For i through nums
            # Calculate target by subtracting i from both sides.
            # Perform a two pointer approach on the remaining 
            # RETURN VALUES NOT INDICES
        output = []
        nums.sort()
        for i in range(len(nums)):
            left, right = i+1, len(nums)-1
            if i > 0 and  nums[i] == nums[i-1]:
                continue
            while left < right:
                mysum = nums[left] + nums[right] + nums[i]
                # print(str(nums[i])  + ", " + str(nums[right]) + ", " + str(nums[left]))

                if mysum == 0:
                    # print("This runs")
                    output.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left-1]:
                        left += 1
                    
                elif mysum > 0:
                    right -= 1
                    continue
                else:
                    left += 1
                    continue
        return output
            
