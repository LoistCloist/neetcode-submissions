class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Same anagram solution.
        # Sorted -> [unsorted1, u2, u3]
        mydict = defaultdict(list)
        for s in strs:
            og = s
            after = ''.join(sorted(list(s)))
            mydict[after].append(og)
        
        return list(mydict.values())