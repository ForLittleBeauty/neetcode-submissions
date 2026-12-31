class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = [ (p,s) for p,s in zip(position,speed) ]
        pairs.sort(reverse=True)
        time = []
        count = 0
        for i in range(len(pairs)):
            cur = (target-pairs[i][0])/pairs[i][1]
            if not time:
                time.append(cur)
                count += 1
            else:
                while time and cur>time[-1]:
                     time.pop()
                if not time:
                    count += 1
                time.append(cur)
        return count
                    