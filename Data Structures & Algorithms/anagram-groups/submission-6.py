class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)
        for s in strs:
            sorted_text = "".join(sorted(s))
            d[sorted_text].append(s)
        return list(d.values())