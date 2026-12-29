class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded=""
        for e in strs:
            encoded += str(len(e))+"#"+e
        return encoded
        

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            number_str=""
            while s[i]!="#":
                number_str += s[i]
                i+=1
            number = int(number_str)
            res.append(s[i+1:i+number+1])
            i+=number+1
        return res