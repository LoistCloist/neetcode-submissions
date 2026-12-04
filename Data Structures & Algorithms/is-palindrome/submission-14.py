class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s)-1
        s = s.lower()
        valid = set("abcdefghijklmnopqrstuvwxyz0123456789")
        while left < right:
            if s[left] not in valid:
                left += 1
                continue
            if s[right] not in valid:
                right -= 1
                continue
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True