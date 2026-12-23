class Solution:
    def trap(self, height: List[int]) -> int:
        max_left = [0] * len(height)
        max_right = [0] * len(height)
        m = 0 
        for i in range(len(height)):
            m = max(m, height[i])
            max_left[i] = m
        m = 0
        for i in range(len(height)-1, -1, -1):
            m = max(m, height[i])
            max_right[i] = m
        min_both = [0] * len(height)
        for i in range(len(height)):
            min_both[i] = min(max_left[i], max_right[i])
        res = 0
        for i in range(len(height)):
            res += min_both[i] - height[i]
        return res