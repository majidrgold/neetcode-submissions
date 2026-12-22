class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # # 1. Brute Force
        # nums.sort()
        # res = set()
        # n = len(nums)
        # for i in range(n):
        #     for j in range(i+1, n):
        #         for k in range(j+1, n):
        #             if nums[i] + nums[j] + nums[k] == 0:

        #                 res.add(tuple([nums[i], nums[j], nums[k]]))
        
        # return list(res)
        # # O(n^3), O(m)
        # # 2. Hashmap
        # nums.sort()
        # count = {}
        # for num in nums:
        #     count[num] = count.get(num, 0) + 1
        
        # res = []
        # n = len(nums)
        # for i in range(n):
        #     count[nums[i]] -= 1
        #     # skip duplicate
        #     if i and nums[i] == nums[i-1]:
        #         continue
        #     for j in range(i + 1, n):
        #         count[nums[j]] -= 1
        #         # skip duplicate
        #         if j - 1 > i and nums[j] == nums[j-1]:
        #             continue
        #         target = - (nums[i] + nums[j])
        #         if count.get(target, 0) > 0:
        #             res.append([nums[i], nums[j], target])
            
        #     for j in range(i + 1, n):
        #         count[nums[j]] += 1
        
        # return res
        # # O(n^2), O(n)
        # 3. Two Pointer
        nums.sort()
        n = len(nums)
        res = []
        for i in range(n):
            if nums[i] > 0:
                break
            if i and nums[i] == nums[i - 1]:
                continue
            l, r = i + 1, n - 1
            while l < r:
                three_sum = nums[i] + nums[l] + nums[r]
                if three_sum > 0:
                    r -= 1
                elif three_sum < 0:
                    l += 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
        
        return list(res)
        # O(n^2), O(1)





                
        