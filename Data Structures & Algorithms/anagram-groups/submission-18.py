class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # # Sort as key 
        # groups = defaultdict(list)
        # for s in strs:
        #     k = ''.join(sorted(s))
        #     groups[k].append(s)
        # return list(groups.values())
        # # O(n.klogk), O(n.k)
        # Ust tuple list as key:
        groups = defaultdict(list)
        base = ord('a')
        for s in strs:
            k = [0] * 26
            for c in s:
                k[ord(c) - base] += 1
            groups[tuple(k)].append(s)
        
        return list(groups.values())

        