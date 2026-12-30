class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0]*len(temperatures)
        stack = []
        for i in range(len(temperatures)):
            if not stack:
                stack.append((temperatures[i],i))
            else:
                if temperatures[i]>stack[-1][0]:
                    while stack and temperatures[i]>stack[-1][0]:
                        t,index = stack.pop()
                        res[index] = i-index
                    stack.append((temperatures[i],i))   
                else:
                    stack.append((temperatures[i],i))
        return res