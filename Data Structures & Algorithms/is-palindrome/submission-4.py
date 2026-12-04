class Solution:
    def isPalindrome(self, s: str) -> bool:
        p1 = 0
        p2 = len(s) - 1
        
        s = s.lower()
        alpha = "abcdefghijklmnopqrstuvwxyz"
        num = "0123456789"

        while (p1 < p2):
            if (s[p1] not in alpha and s[p1] not in num):
                p1 += 1
                continue
            if (s[p2] not in alpha and s[p2] not in num):
                p2 -= 1
                continue
            if (s[p1] == s[p2]):
                p1 += 1
                p2 -= 1
                continue
            else:
                return False

        return True