class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # sort strings and then compare
        groups = {}
        for idx, s in enumerate(strs):
            sorted_str = "".join(sorted(s))
            if sorted_str in groups:
                groups[sorted_str].append(s)
            else:
                groups[sorted_str] = [s]
        return list(groups.values())