class Solution:
    def minOperations(self, nums: list[int]) -> int:
        parent = {}

        def find(x):
            if x not in parent:
                parent[x] = x
            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]

        count = 0
        n = len(nums)
        for i in range(n//2):
            a = nums[i]
            b = nums[n-1-i]

            pa = find(a)
            pb = find(b)

            if pa != pb:
                parent[pa] = pb
                count += 1
        return count