class Solution:
    def isValid(self, s: str) -> bool:
        s_map = {"{":"}",
                "[":"]",
                "(":")"}
        st = []
        for c in s:
            if st and st[-1] in ("{","[","(") and s_map[st[-1]] == c:
                st.pop()
            else:
                st.append(c)
        return not st
