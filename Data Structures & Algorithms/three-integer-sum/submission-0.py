class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        for i in range(len(nums)-2):
            if i>0 and nums[i]==nums[i-1]:
                continue
            target = -nums[i]
            left = i+1
            right = len(nums)-1
            while left<right:
                if left>i+1 and nums[left]==nums[left-1]:
                    left+=1
                    continue
                if nums[left]+nums[right] == target:
                    res.append([-target,nums[left],nums[right]])
                    left+=1
                    continue
                elif nums[left]+nums[right] > target:
                    right -= 1
                else:
                    left += 1
        return res
                