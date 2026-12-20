class Solution(object):
    def nextGreaterElements(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        stack = []
        n = len(nums)
        result = ["*"]*n
        for i in range(n-1,-1,-1):
            while stack and stack[-1] <= nums[i]:
                stack.pop()
            if stack:
                result[i] = stack[-1]
            stack.append(nums[i])
        
        for i in range(n-1,-1,-1):
            if result[i] == "*":
                while stack and stack[-1] <= nums[i]:
                    stack.pop()
                if stack:
                    result[i] = stack[-1]
                else:
                    result[i] = -1
        return result
            