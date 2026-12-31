class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = [ (p,s) for p,s in zip(position,speed) ]
        pairs.sort(reverse=True)
        preTime = (target-pairs[0][0])/pairs[0][1]
        count = 1
        for i in range(1,len(pairs)):
            curTime = (target-pairs[i][0])/pairs[i][1]
            if curTime > preTime:
                count+=1
                preTime=curTime
        return count
                    