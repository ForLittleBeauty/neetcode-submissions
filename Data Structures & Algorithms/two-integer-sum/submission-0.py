class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        rec = dict()
        for i,num in enumerate(nums):
            if num in rec:
                return [rec[num],i]
            else:
                rec[target-num]=i
        return [-1,-1]

        