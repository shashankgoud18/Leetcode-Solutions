class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        #Brute Force
        # for i in range(len(nums)):
        #     for j in range(i+1,len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i,j]

        # return []

        #Optimal 
        hmap = {}
        for i in range(len(nums)):
            need = target - nums[i] 

            if need in hmap:
                return [hmap[need],i]
            
            hmap[nums[i]] = i
        
        return []


        