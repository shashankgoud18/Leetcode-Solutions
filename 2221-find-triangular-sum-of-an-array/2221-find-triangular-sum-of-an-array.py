class Solution:
    def triangularSum(self, nums: list[int]) -> int:
        new_nums = []
        n = len(nums)
        while n > 1:
            for i in range(len(nums)-1):
                summ = nums[i] + nums[i+1]
                new_nums.append(summ%10)
            nums = new_nums[::]
            new_nums = []
            n-=1
        return nums[0]

