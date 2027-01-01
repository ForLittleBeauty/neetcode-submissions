class Solution:
    def findMin(self, nums: List[int]) -> int:
        l,r = 0,len(nums)-1
        while l<=r:
            mid = l+(r-l)//2
            print(l,r,mid)
            if nums[l]<=nums[r]: #说明在单边区域了
                if nums[mid]<nums[l]:
                    l = mid
                else:
                    r = mid-1
            else:
                if nums[mid]<nums[r]:
                    r = mid
                else:
                    l = mid + 1
        return nums[l]
                