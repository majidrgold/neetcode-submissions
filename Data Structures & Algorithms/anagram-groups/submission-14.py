class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Sort as key 
        groups = defaultdict(list)
        for s in strs:
            k = ''.join(sorted(s))
            groups[k].append(s)
        return list(groups.values())
        # O(n.klogk), O(n.k)
        