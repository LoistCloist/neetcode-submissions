class Solution:

    def encode(self, strs: List[str]) -> str:
        my_str = ""
        for i in strs:
            my_str += i
            my_str += "😀" # Any non-ascii but string-valid character will do.
        return my_str

    def decode(self, s: str) -> List[str]:
        my_str = ""
        ls = []
        for i in range(len(s)):
            if s[i] == "😀":
                ls.append(my_str)
                my_str = ""
                continue
            my_str += s[i]
        return ls

        
