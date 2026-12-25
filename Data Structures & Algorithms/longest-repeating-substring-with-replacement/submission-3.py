class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # sliding window technique.
        count = defaultdict(int)
        maxf = 0
        l = 0
        res = 0
        for r in range(len(s)):
            count[s[r]] += 1
            maxf = max(maxf, count[s[r]])
            window = r - l + 1
            while window - maxf > k: # the number of corrections needed is greater than the no. of corrections
                count[s[l]] -= 1
                l += 1
                window = r - l + 1
            res = max(res, window)
        return res
                