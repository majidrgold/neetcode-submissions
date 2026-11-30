class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        left, right = 1, 1
        m_l, m_r = [1] * n, [1] * n
        cur = 1
        for i in range(n):
            m_l[i] = cur
            cur *= nums[i]
        cur = 1
        for j in range(n - 1, -1, -1):
            m_r[j] = cur
            cur *= nums[j]
        res = [0] * n
        for i in range(n):
            res[i] = m_l[i] * m_r[i]

        return res   
        # O(n), O(n)      
        # Optimise 1 Path
        n = len(nums)
        left, right = 1, 1
        m_l, m_r = [1] * n, [1] * n
        cur_, cur_r = 1, 1
        for i in range(n):
            m_l[i] = cur_l
            m_r[n - i - 1] = cur_r
            cur_l *= nums[i]
            cur_r *= nums[n - i - 1]

        res = [0] * n
        for i in range(n):
            res[i] = m_l[i] * m_r[i]

        return res  


        