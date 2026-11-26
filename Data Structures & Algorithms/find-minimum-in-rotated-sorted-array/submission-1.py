class Solution:
    def findMin(self, nums: List[int]) -> int:
        a = 0
        b = len(nums)-1
        while a < b:
            m = (a+b)//2
            print([a,m,b])
            if nums[m] > nums[b]:
                a = m+1
            elif nums[m] <= nums[b]:
                b = m
        return nums[a]
                
