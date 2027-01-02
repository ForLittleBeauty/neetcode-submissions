class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums1,nums2 = nums2,nums1
        
        l,r = 0,len(nums1)-1
        total = len(nums1)+len(nums2)
        half = (total + 1)//2
        while True:
            i = (l+r)//2
            j = half - i - 2

            minA = nums1[i] if i>=0 else float("-inf")
            maxA = nums1[i+1] if i<len(nums1)-1 else float("inf")
            minB = nums2[j] if j>=0 else float("-inf")
            maxB = nums2[j+1] if j<len(nums2)-1 else float("inf")

            if minA<=maxB and minB<=maxA:
                if total%2:
                    return max(minB,minA)
                else:
                    return (max(minA,minB)+min(maxA,maxB))/2
            elif minA>maxB:
                r = i-1
            else:
                l = i+1

        return 0