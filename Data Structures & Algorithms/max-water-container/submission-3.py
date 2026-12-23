class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        area = 0
        while l < r:
            h = min(heights[l], heights[r])
            area = max(area, h * (r - l))
            if heights[r] > heights[l]:
                # print("L", l, area)
                l += 1
            else: 
                # print("R", r, area)

                r -= 1
        return area

                 
        