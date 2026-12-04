class Solution:
    def waysToMakeFair(self, nums: list[int]) -> int:
        # count = 0
        # for i in range(len(nums)):
        #     temp = nums[:i] + nums[i+1:]
        #     even_sum = 0
        #     odd_sum = 0
        #     for j in range(len(temp)):
        #         if j%2 == 0:
        #             even_sum += temp[j]
        #         else:
        #             odd_sum += temp[j]

        #     if even_sum == odd_sum:
        #         count += 1 
        
        # return count

        total_even = 0
        total_odd = 0
        for i in range(len(nums)):
            if i%2 == 0:
                total_even += nums[i]
            else:
                total_odd += nums[i]

        left_even = 0
        left_odd = 0
        count = 0

        for i,val in enumerate(nums):
            if i%2==0:
                right_even = total_even - left_even - val
                right_odd = total_odd - left_odd
            else:
                right_even = total_even - left_even
                right_odd = total_odd - left_odd - val
            
            #Parity changes
            new_even = left_even + right_odd
            new_odd = left_odd + right_even

            if new_even == new_odd:
                count += 1 
            
            if i%2 == 0:
                left_even += val
            else:
                left_odd += val
        
        return count