class Solution:
    def trap(self, height: List[int]) -> int:
        # # Prefix and suffix max arrays
        # if n == 0:
        #     return 0
        # n = len(height)
        # left_max = [0] * n
        # right_max = [0] * n


        # left_max[0] = height[0]
        # for i in range(1, n):
        #     left_max[i] = max(left_max[i - 1], height[i])

        # right_max[-1] = height[-1]
        # for i in range(n - 2, -1, -1):
        #     right_max[i] = max(right_max[i + 1], height[i])
        
        # return sum(min(left_max[i], right_max[i]) - height[i] for i in range(n))
        # # O(n), O(n)
        # Two ointer
        if not height:
            return 0
        l, r = 0, len(height) - 1
        left_max, right_max = height[l], height[r]
        water = 0
        while l < r:
            if left_max < right_max:
                l += 1
                left_max = max(left_max, height[l])
                water +=  left_max - height[l]
            else:
                r -= 1
                right_max = max(right_max, height[r])
                water += right_max - height[r]


        return water



        


        