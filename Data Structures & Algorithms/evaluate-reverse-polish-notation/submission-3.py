import math
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        res = []
        for token in tokens:
            if token in ("+","-","*","/"):
                right = res.pop()
                left = res.pop()
                if token == "+":
                    res.append(left+right)
                elif token == "-":
                    res.append(left-right)
                elif token == "*":
                    res.append(left*right)
                else:
                    res.append(math.trunc(left/right))
            else:
                res.append(int(token))
        return res[0]