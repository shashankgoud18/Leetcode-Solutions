class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        #Brute Force
        # for i in range(len(nums)):
        #     for j in range(i+1,len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i,j]

        # return []

        #Optimal 
        # hmap = {}
        # for i in range(len(nums)):
        #     need = target - nums[i] 

        #     if need in hmap:
        #         return [hmap[need],i]
            
        #     hmap[nums[i]] = i
        
        # return []

        #Without hashmap
        arr = [(num,i) for i,num in enumerate(nums)]
        arr.sort()

        left = 0
        right = len(arr)-1

        while left < right:
            summ = arr[left][0] + arr[right][0]
            if summ == target:
                return [arr[left][1],arr[right][1]]
            elif summ < target:
                left += 1 
            else:
                right -= 1 
        return []
            

        