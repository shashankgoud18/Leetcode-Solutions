class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        
        for i in range(len(arr)):
            if arr[i] <= k:
                k += 1 
            else:
                break
            
        return k 