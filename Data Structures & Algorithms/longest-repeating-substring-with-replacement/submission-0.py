import heapq

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        res = 0 # longest character string
        left = 0
        maxf = 0
        for right in range(len(s)):
            count[s[right]] = 1 + count.get(s[right], 0) # get value or zero
            maxf = max(maxf, count[s[right]]) # get the current maxf for substring.
            # while window - maxf > k
            # meaning while not fixable by k fixes.
            # we shift window by l + 1 
            while (right - left + 1) - maxf > k:
                count[s[left]] -= 1 
                left += 1
            # Either this window is longest or prev is longest
            res = max(res, right - left + 1)
        return res