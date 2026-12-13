class Solution:
    def countSubstrings(self, s: str, c: str) -> int:
        from collections import Counter
        c1=Counter(s)
        m=c1[c]
        return int(m*(m+1)/2)
        