class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Sort as key 
        seen = {}
        for s in strs:
            k = ''.join(sorted(s))
            if k in seen:
                seen[k].append(s)
            else:
                seen[k] = [s]
        return [value for value in seen.values()]
        # O(nklogk), O(n)
        