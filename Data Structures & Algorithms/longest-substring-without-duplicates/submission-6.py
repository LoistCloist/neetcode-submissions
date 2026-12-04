class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        exists = set()
        maximum = 0
        for i in range(len(s)):
            right = i
            while s[right] in exists:
                exists.remove(s[left])
                left += 1
            exists.add(s[right])
            maximum = max(maximum, right - left + 1)
        return maximum
