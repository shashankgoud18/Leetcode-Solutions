class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        fm = sm = float('-inf')

        for num in nums:
            if abs(num) > fm:
                sm = fm
                fm = abs(num)
            elif abs(num) <= fm and  abs(num) > sm:
                sm = abs(num)
        
        return fm*sm*(10**5)
        