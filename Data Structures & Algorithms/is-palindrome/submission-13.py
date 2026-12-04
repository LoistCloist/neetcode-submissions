class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) -1
        alpha = set("abcdefghijklmnopqrstuvwxyz0123456789")
        s = s.lower()
        while left < right:
            print("left: " + s[left])
            print("right: " + s[right])
            if s[left] not in alpha:
                left += 1
                continue
            if s[right] not in alpha:
                right -= 1
                continue
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True