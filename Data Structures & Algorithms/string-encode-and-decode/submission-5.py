class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for s in strs:
            output += str(len(s)) + "#" + s
        return output
    def decode(self, s: str) -> List[str]:
        print(s)
        curr = 0
        res = []
        num = ""
        while curr < len(s):
            if s[curr] == "#":
                res.append(s[curr+1:curr+int(num)+1])
                curr += int(num)+1
                num = ""
            else:
                num += s[curr]
                curr += 1
        return res