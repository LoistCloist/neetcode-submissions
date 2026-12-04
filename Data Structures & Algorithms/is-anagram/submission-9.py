class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        sl = sorted(list(s))
        tl = sorted(list(t))

        for i in range(len(s)):
            if sl[i] != tl[i]:
                return False
        return True