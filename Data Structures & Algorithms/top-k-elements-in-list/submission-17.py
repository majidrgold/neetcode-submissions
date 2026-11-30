class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # # 1. sort 
        # from collections import Counter
        
        # counts = Counter(nums)
        # return sorted(counts, key=counts.get, reverse=True)[:k]
        # O(n + m log m), O(n)
        # # 2.min heap
        import heapq
        counts = Counter(nums)
        heap = []
        for num, freq in counts.items():
            heapq.heappush(heap, (freq, num))
            if len(heap) > k:
                heapq.heappop(heap)

        res = [heapq.heappop(heap)[1] for i in range(k)]
        
        return res
        # O(n.logk), O(n)
        # # 3. Bucket sort
        # counts = Counter(nums)
        # buckets = [[] for _ in  range(len(nums) + 1)]
        # for num, count in counts.items():
        #     buckets[count].append(num)
        # res = []
        # for freq in range(len(buckets) - 1, 0, -1):
        #     for num in buckets[freq]:
        #         res.append(num)
        #     if len(res) == k:
        #         return res
        
        # return res
        # # O(n), O(n)






        