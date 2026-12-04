class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_dict = dict()
        t_dict = dict()
        slen = len(s)
        for i in range(slen):
            s_dict[s[i]] = s_dict.get(s[i], 0) + 1
            t_dict[t[i]] = t_dict.get(t[i], 0) + 1
        for i in s:
            if i not in t_dict or s_dict[i] != t_dict[i]:
                return False
        return True
