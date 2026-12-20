class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        n = len(nums2)
        stack = []
        nge = {}
        result = [-1]*n
        for i in range(n-1,-1,-1):
            while stack and stack[-1] <= nums2[i]:
                stack.pop()
            if stack:
                nge[nums2[i]] = stack[-1]
            else:
                nge[nums2[i]] = -1
            stack.append(nums2[i])
        return [nge[num] for num in nums1]


        
