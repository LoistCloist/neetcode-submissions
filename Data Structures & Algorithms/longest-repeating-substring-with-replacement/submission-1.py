import heapq

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = defaultdict(int)
        left = 0
        res = 0
        maxf = 0
        for right in range(len(s)):
            count[s[right]] += 1
            maxf = max(maxf, count[s[right]])
            window = (right - left + 1)
            while window - maxf > k:
                count[s[left]] -= 1
                left += 1
                window = right - left + 1
            res = max(res, window)
        return res
