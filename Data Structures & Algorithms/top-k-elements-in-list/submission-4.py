import collections
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = collections.Counter(nums)
        res = []
        for i,e in enumerate(sorted(count.items(),reverse=True,key=lambda x:x[1])):
            if k>i:
                res.append(e[0])
        return res
            
        