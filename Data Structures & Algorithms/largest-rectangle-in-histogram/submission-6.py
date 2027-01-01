class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        rec = []
        res = 0
        for i in range(len(heights)):
            h = heights[i]
            if not rec:
                rec.append((i,h))
            else:
                if h>=rec[-1][1]:
                    rec.append((i,h))
                else:
                    while rec and h<rec[-1][1]:
                        p,height = rec.pop()
                        res = max(res,(i-p)*height)
                    rec.append((p,h))
        
        right = len(heights)-1
        #print(rec)
        while rec:
            p,h = rec.pop()
            #print(right,p,h,(right-p)*h)
            res = max(res,(right-p+1)*h)
        return res
                    