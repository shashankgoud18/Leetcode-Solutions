class Solution(object):
    def subarraysWithKDistinct(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        def helper(k):
            h_map = {}
            n = len(nums)
            count = 0
            left = 0
            right = 0
            while right < n:
                h_map[nums[right]] = h_map.get(nums[right],0) + 1
                while len(h_map) > k:
                    h_map[nums[left]] -= 1 
                    if h_map[nums[left]] == 0:
                        del h_map[nums[left]]
                    left += 1
                count += right-left+1
    
                right += 1 
            return count
        
        return helper(k) - helper(k-1)


        