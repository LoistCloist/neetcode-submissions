class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s)-1
        valid = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
        while left < right:
            while left < right and s[left] not in valid:
                left += 1
            while left < right and s[right] not in valid:
                right -= 1
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True