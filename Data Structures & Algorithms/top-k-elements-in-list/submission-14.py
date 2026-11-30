class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # # 1
        # from collections import Counter
        
        # counts = Counter(nums)
        # return sorted(counts, key=counts.get, reverse=True)[:k]
        # O(n + m log m), O(n)
        # Bucket sort
        counts = Counter(nums)
        freq = [[] for _ in  range(len(nums) + 1)]
        for num, count in counts.items():
            freq[count].append(num)
        res = []
        for i in range(len(nums), 0, -1):
            res.extend(freq[i])
        return res[:k]






        