class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complement = {}
        for i, num in enumerate(nums):
            remaining = target - num
            if remaining in complement:
                return [complement[remaining][0], i]
            else:
                complement[num] = (i, remaining)
        

        
        
