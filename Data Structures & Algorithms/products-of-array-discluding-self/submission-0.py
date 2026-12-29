import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [nums[0]]
        for i in range(1,len(nums)):
            prefix.append(prefix[-1]*nums[i])
        suffix = [nums[-1]]
        for i in range(len(nums)-2,-1,-1):
            suffix.append(nums[i]*suffix[-1])
        suffix = suffix[::-1]

        res = [suffix[1]]
        i = 1
        while i<len(nums)-1:
            res.append(prefix[i-1]*suffix[i+1])
            i+=1
        res.append(prefix[-2])
        return res
        
        