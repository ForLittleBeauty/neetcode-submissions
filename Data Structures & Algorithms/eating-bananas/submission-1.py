class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        while l<r:
            mid = l+(r-l)//2
            target = sum(math.ceil(pile/mid) for pile in piles) # hours we need
            if target <= h:
                r = mid
            elif target > h:
                l = mid + 1
        return l
